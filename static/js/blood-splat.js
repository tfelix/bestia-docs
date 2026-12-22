// Mixes one blood stain from splat masks: the shape once, then the colour for each age. No DOM in here, so
// node can load it for checks. Mirrors the client's Game/World/Blood/BloodSplat.cs, which has to paint the
// same stain from the same values: change both or neither.
(function (root) {
  "use strict";

  // The mask atlas holds this many columns of cells, each this many pixels across.
  const COLUMNS = 4;
  const CELL = 128;

  // How far from its edge a mask still knows the distance, as a share of the splat's width.
  const REACH = 24 / 208;

  const MASK_CELLS = { splashes: [0, 1, 2, 4, 5], round: [6, 8, 3], shreds: [7, 9, 10, 11] };

  const clamp = (value, low = 0, high = 1) => Math.min(high, Math.max(low, value));
  const mix = (from, to, share) => from + (to - from) * share;

  function smooth(from, to, value) {
    const share = clamp((value - from) / (to - from));
    return share * share * (3 - 2 * share);
  }

  // Xorshift, because the client has to roll the same numbers.
  function dice(seed) {
    let state = seed >>> 0 || 1;
    return () => {
      state = (state ^ (state << 13)) >>> 0;
      state = (state ^ (state >>> 17)) >>> 0;
      state = (state ^ (state << 5)) >>> 0;
      return state / 4294967296;
    };
  }

  function hash(x, y) {
    let mixed = (Math.imul(x, 374761393) + Math.imul(y, 668265263)) >>> 0;
    mixed = Math.imul(mixed ^ (mixed >>> 13), 1274126177) >>> 0;
    return ((mixed ^ (mixed >>> 16)) >>> 0) / 4294967296;
  }

  function noise(x, y) {
    const left = Math.floor(x);
    const top = Math.floor(y);
    const across = smooth(0, 1, x - left);
    const down = smooth(0, 1, y - top);
    return mix(
      mix(hash(left, top), hash(left + 1, top), across),
      mix(hash(left, top + 1), hash(left + 1, top + 1), across),
      down,
    );
  }

  // Distance to a mask's edge as a share of its width, positive inside, bilinearly sampled.
  function edgeDistance(atlas, cell, u, v) {
    const row = CELL * COLUMNS;
    const x = clamp((u * 208 + 24) / 256) * (CELL - 1);
    const y = clamp((v * 208 + 24) / 256) * (CELL - 1);
    const left = Math.min(Math.trunc(x), CELL - 2);
    const top = Math.min(Math.trunc(y), CELL - 2);
    const at = (Math.floor(cell / COLUMNS) * CELL + top) * row + (cell % COLUMNS) * CELL + left;
    const value = mix(
      mix(atlas[at], atlas[at + 1], x - left),
      mix(atlas[at + row], atlas[at + row + 1], x - left),
      y - top,
    );
    return ((value - 128) / 127) * REACH;
  }

  // The side, in metres, of the square of ground a stain is drawn on.
  function extent(look) {
    return look.size * (1.25 + 2.1 * look.spread);
  }

  // atlas: one byte per pixel, 128 on a splat's edge and more inside it. pixels: how many across to draw.
  function shape(atlas, look, seed, pixels) {
    const random = dice(seed * 7919 + 17);
    const cells = MASK_CELLS[look.masks];
    const metres = extent(look) / pixels;
    const cover = new Float32Array(pixels * pixels);
    const depth = new Float32Array(pixels * pixels);
    const rim = new Float32Array(pixels * pixels).fill(1);
    const towards = random() * Math.PI * 2;

    // inside: metres to the edge of what is being laid, positive inside it.
    function put(at, inside, thickness, soft) {
      const covered = smooth(-soft, soft, inside);
      if (covered <= 0) return;
      cover[at] = Math.max(cover[at], covered);
      depth[at] = Math.max(depth[at], clamp(inside / thickness));
      // An edge in the middle of another pool is no edge, so the least rim wins.
      rim[at] = Math.min(rim[at], clamp(1 - inside / thickness));
    }

    function forPixelsWithin(centreX, centreY, reach, visit) {
      const first = (centre) => Math.max(0, Math.trunc((centre - reach) / metres + pixels / 2));
      const last = (centre) => Math.min(pixels - 1, Math.trunc((centre + reach) / metres + pixels / 2));
      for (let y = first(centreY); y <= last(centreY); y++) {
        for (let x = first(centreX); x <= last(centreX); x++) {
          visit(
            y * pixels + x,
            (x + 0.5 - pixels / 2) * metres - centreX,
            (y + 0.5 - pixels / 2) * metres - centreY,
          );
        }
      }
    }

    function stamp(cell, centreX, centreY, size, angle, squash) {
      const cos = Math.cos(angle);
      const sin = Math.sin(angle);
      const soft = Math.max(metres, look.soft * size * 0.06);
      forPixelsWithin(centreX, centreY, size * 0.75, (at, dx, dy) => {
        const u = (dx * cos + dy * sin) / size + 0.5;
        const v = (-dx * sin + dy * cos) / (size * squash) + 0.5;
        if (u < -0.1 || v < -0.1 || u > 1.1 || v > 1.1) return;
        put(at, edgeDistance(atlas, cell, u, v) * size, size * 0.1, soft);
      });
    }

    // A flung drop, stretched along the way it flew and thin at the end it came from.
    function drop(centreX, centreY, radius, angle, stretch) {
      const cos = Math.cos(angle);
      const sin = Math.sin(angle);
      forPixelsWithin(centreX, centreY, radius * stretch * 1.3, (at, dx, dy) => {
        const flown = dx * cos + dy * sin;
        const across = (-dx * sin + dy * cos) * (1 + 0.55 * clamp(-flown / (radius * stretch)));
        const along = flown / stretch;
        put(
          at,
          radius - Math.sqrt(along * along + across * across),
          Math.max(radius, 0.02),
          Math.max(metres, radius * 0.15),
        );
      });
    }

    const cell = () => cells[Math.trunc(random() * cells.length)];

    function aim(distance, wide) {
      const angle =
        random() < look.spray ? towards + (random() + random() - 1) * wide : random() * Math.PI * 2;
      return [Math.cos(angle) * distance, Math.sin(angle) * distance, angle];
    }

    stamp(cell(), 0, 0, look.size, towards + random() * 0.6, 1 - 0.3 * look.spray);

    for (let i = 0; i < look.layers; i++) {
      const [x, y] = aim(look.size * (0.25 + 0.4 * random() * (1 + look.spread)), 1.1);
      stamp(cell(), x, y, look.size * (0.35 + 0.35 * random()), random() * 6.3, 1);
    }

    for (let i = 0; i < look.drops; i++) {
      const far = Math.pow(random(), 1.4);
      const [x, y, angle] = aim(look.size * (0.42 + 0.1 * random() + far * look.spread * 0.95), 0.8);
      const radius = look.size * (0.012 + 0.045 * Math.pow(random(), 2.2)) * (1.25 - 0.7 * far);
      drop(x, y, radius, angle, 1 + random() * (0.5 + 2.6 * far * (0.4 + look.spray)));
    }

    return { pixels, metres, seed, cover, depth, rim };
  }

  const channels = (hex) => [1, 3, 5].map((at) => parseInt(hex.slice(at, at + 2), 16));

  // age: 0 at the moment of death, 1 when the stain is gone. Returns RGBA8 and one roughness byte per pixel.
  function colour(form, look, age) {
    const { pixels, cover, depth, rim, seed } = form;
    const rgba = new Uint8ClampedArray(pixels * pixels * 4);
    const rough = new Uint8Array(pixels * pixels);
    const fresh = channels(look.fresh);
    const dry = channels(look.dry);
    const dried = smooth(0.04, 0.4, age);
    const worn = smooth(0.45, 1, age);
    const matte = Math.max(dried, smooth(0.02, 0.12, age) * 0.5);
    const scale = form.metres * 5;

    for (let i = 0; i < cover.length; i++) {
      if (!cover[i]) continue;

      const x = (i % pixels) * scale + seed * 13;
      const y = Math.floor(i / pixels) * scale + seed * 7;
      const grain = noise(x, y) * 0.6 + noise(x * 3.1, y * 3.1) * 0.4;
      const deep = depth[i];

      // Fresh blood darkens where it is deep, dried blood along its edge.
      const shade =
        (1 - look.core * 0.62 * deep * (1 - 0.5 * dried)) *
        (1 - look.rim * Math.pow(rim[i], 5) * mix(0.35, 0.6, dried)) *
        (1 - 0.22 * dried * grain);

      const hold = grain * 0.55 + deep * 0.45 + 0.12 * (1 - worn);
      const alpha =
        cover[i] *
        mix(look.opacity * mix(0.82, 1, deep), look.opacity * 0.85, dried) *
        smooth(worn * 1.15 - 0.15, worn * 1.15 + 0.1, hold);

      for (let k = 0; k < 3; k++) rgba[i * 4 + k] = mix(fresh[k], dry[k], dried) * shade;
      rgba[i * 4 + 3] = alpha * 255;
      rough[i] = Math.round(255 * mix(1 - look.gloss * (0.55 + 0.4 * deep), 0.96, matte));
    }

    return { rgba, rough };
  }

  const api = { extent, shape, colour };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.BloodSplat = api;
})(typeof window !== "undefined" ? window : globalThis);
