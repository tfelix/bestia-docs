// The 3D stage of the blood editor: ground, grass and two bodies for scale, drawn with WebGL 2. The blood comes
// in as one painted map of the ground, see blood-editor-ui.js.
(function () {
  "use strict";

  const MAP_METRES = 24; // Side of the square of ground the blood map covers.
  const FIELD_METRES = 17; // Radius of the grass.
  const MOST_KILLS = 8;
  const GAME_VIEW = { yaw: 0, pitch: 0.61, distance: 9 };

  // x, z, radius and height of the two bodies.
  const BODIES = [-0.6, -0.2, 0.42, 0.9, 3.9, -2.6, 0.62, 0.5];

  const COMMON = `#version 300 es
precision highp float;
const vec3 SUN = vec3(.424, .755, .5), FOG = vec3(.0026, .0103, .0052);
uniform sampler2D blood, wet;
uniform vec3 eye;
vec2 mapped(vec2 p) { return p / ${MAP_METRES}. + .5; }
vec4 stain(vec2 p) {
  vec4 c = texture(blood, mapped(p));
  return vec4(pow(c.rgb / max(c.a, .004), vec3(2.2)), c.a);
}
vec4 shown(vec3 c, vec3 p, float from) {
  c = mix(c, FOG, smoothstep(from, ${FIELD_METRES}., length(p.xz)));
  return vec4(pow(clamp(c, 0., 1.), vec3(1. / 2.2)), 1.);
}
float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float noise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  f *= f * (3. - 2. * f);
  return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + 1.), f.x), f.y);
}
`;

  const LAND_VERTEX = `
uniform mat4 clip;
layout(location = 0) in vec2 at;
out vec3 p;
void main() { p = vec3(at.x, 0, at.y); gl_Position = clip * vec4(p, 1); }`;

  const LAND_FRAGMENT = `
uniform sampler2D soil;
uniform float grassy;
uniform vec4 bodies[2];
in vec3 p;
out vec4 o;
void main() {
  vec3 base = pow(texture(soil, p.xz / 4.).rgb, vec3(2.2)) * (.8 + .35 * noise(p.xz * .35));
  vec3 canopy = vec3(.018, .1, .024) * (.75 + .5 * noise(p.xz * .5));
  float far = smoothstep(9., ${FIELD_METRES - 1}., length(p.xz));
  base = mix(base, mix(base * vec3(.34, .5, .3), canopy, far), grassy);

  vec4 s = stain(p.xz);
  vec2 w = texture(wet, mapped(p.xz)).rg;
  float e = .035;
  vec2 slope = vec2(
    texture(wet, mapped(p.xz + vec2(e, 0))).g - texture(wet, mapped(p.xz - vec2(e, 0))).g,
    texture(wet, mapped(p.xz + vec2(0, e))).g - texture(wet, mapped(p.xz - vec2(0, e))).g);
  float gloss = (1. - w.r) * s.a;
  vec3 n = normalize(vec3(-slope.x * .5, 1, -slope.y * .5)), v = normalize(eye - p), h = normalize(v + SUN);

  vec3 c = mix(base, s.rgb, s.a) * (.45 + 1.05 * max(dot(n, SUN), 0.));
  float shade = 1.;
  for (int i = 0; i < 2; i++) {
    vec2 d = p.xz - bodies[i].xy + SUN.xz * bodies[i].w;
    shade *= 1. - .55 * (1. - smoothstep(.4, 1.25, length(d) / bodies[i].z));
  }
  c *= shade;

  float f = pow(1. - max(dot(n, v), 0.), 4.);
  c += gloss * (vec3(.3, .36, .4) * (.012 + .4 * f * f) + vec3(1.5, 1.35, 1.2) * pow(max(dot(n, h), 0.), 160.) * shade);
  o = shown(c, p, 8.);
}`;

  const GRASS_VERTEX = `
uniform mat4 clip;
uniform float time, sway;
uniform vec4 kills[${MOST_KILLS}]; // x, z, reach, how flat the blades lie
uniform vec4 bodies[2];
layout(location = 0) in vec4 vert;
layout(location = 1) in vec4 tuft; // x, z, turn, size
out vec3 p;
out float v, bent;
out vec2 root;
void main() {
  float c = cos(tuft.z), s = sin(tuft.z);
  v = vert.w;
  root = tuft.xy;
  vec3 q = vec3(vert.x * c - vert.z * s, vert.y, vert.x * s + vert.z * c) * tuft.w;

  vec2 push = vec2(0);
  for (int i = 0; i < ${MOST_KILLS}; i++) {
    vec2 d = root - kills[i].xy;
    float l = length(d), k = kills[i].w * (1. - smoothstep(kills[i].z * .55, kills[i].z, l));
    float a = hash(root) * 2.4 - 1.2;
    vec2 away = l > .01 ? d / l : vec2(1, 0);
    away = mat2(cos(a), sin(a), -sin(a), cos(a)) * away;
    if (k > length(push)) push = away * k;
  }
  for (int i = 0; i < 2; i++) {
    vec2 d = root - bodies[i].xy;
    float l = length(d);
    push += d / max(l, .05) * (1. - smoothstep(bodies[i].z * .7, bodies[i].z * 1.5, l));
  }
  bent = min(length(push), 1.);

  float gust = noise(root * .22 - time * vec2(.5, .3));
  vec2 lean = q.y * v * vec2(.5, .28) * (.25 + gust) * sway * (1. - bent) + v * min(q.y * 1.15, .8) * push;
  q.xz += lean;
  q.y -= .5 * dot(lean, lean) / max(q.y, .001);
  q.y = max(q.y, .015 + .05 * v);
  p = q + vec3(root.x, 0, root.y);
  gl_Position = clip * vec4(p, 1);
}`;

  const GRASS_FRAGMENT = `
uniform float dye;
in vec3 p;
in float v, bent;
in vec2 root;
out vec4 o;
void main() {
  float n = noise(root * .45) * .7 + hash(root) * .3;
  vec3 c = mix(vec3(.014, .034, .006), mix(vec3(.02, .16, .042), vec3(.022, .085, .022), n), .1 + .9 * v);
  vec4 s = stain(p.xz);
  float r = texture(wet, mapped(p.xz)).r, k = s.a * dye;
  c = mix(c * (1. - .3 * bent), s.rgb * vec3(1, .75, .7) * (.75 + .8 * v), k);
  vec3 h = normalize(normalize(eye - p) + SUN);
  c = c * 1.2 + k * (1. - r) * vec3(.42, .025, .04) * pow(max(h.y, 0.), 24.) * v * .35;
  o = shown(c, p, 8.);
}`;

  const BODY_VERTEX = `
uniform mat4 clip;
uniform vec4 spot;
layout(location = 0) in vec3 at;
layout(location = 1) in vec3 up;
layout(location = 2) in vec3 tint;
out vec3 p, n, t;
void main() { p = at + vec3(spot.x, 0, spot.y); n = up; t = tint; gl_Position = clip * vec4(p, 1); }`;

  const BODY_FRAGMENT = `
in vec3 p, n, t;
out vec4 o;
void main() {
  vec3 m = normalize(n);
  o = shown(t * (.38 + .22 * m.y + .75 * max(dot(m, SUN), 0.)), p, 12.);
}`;

  const HERO = [{ cy: 0.9, r: 0.3, h: 1.2, tint: [0.62, 0.66, 0.66] }];
  const BEAST = [
    { cy: 0.46, r: 0.55, squash: 0.86, tint: [0.62, 0.27, 0.06] },
    { cx: -0.19, cy: 0.62, cz: 0.44, r: 0.1, tint: [0.9, 0.9, 0.85] },
    { cx: 0.19, cy: 0.62, cz: 0.44, r: 0.1, tint: [0.9, 0.9, 0.85] },
    { cx: -0.19, cy: 0.62, cz: 0.52, r: 0.05, tint: [0.01, 0.01, 0.01] },
    { cx: 0.19, cy: 0.62, cz: 0.52, r: 0.05, tint: [0.01, 0.01, 0.01] },
  ];

  // grounds: name -> image URL. blade: the grass mesh. onKill(x, z): the ground was clicked there.
  // Returns null where the browser has no WebGL 2.
  function create(canvas, grounds, blade, onKill) {
    const gl = canvas.getContext("webgl2", { antialias: true, alpha: false });
    if (!gl) return null;

    const still = matchMedia("(prefers-reduced-motion: reduce)");
    const view = { ...GAME_VIEW };
    let ground = "meadow";
    let kills = [];
    let look = { blades: 1, flat: 0 };
    let dirty = true;
    let visible = true;

    function program(vertex, fragment) {
      const linked = gl.createProgram();
      for (const [type, source] of [
        [gl.VERTEX_SHADER, vertex],
        [gl.FRAGMENT_SHADER, fragment],
      ]) {
        const shader = gl.createShader(type);
        gl.shaderSource(shader, COMMON + source);
        gl.compileShader(shader);
        if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(shader));
        gl.attachShader(linked, shader);
      }
      gl.linkProgram(linked);
      if (!gl.getProgramParameter(linked, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(linked));

      const at = {};
      for (let i = 0; i < gl.getProgramParameter(linked, gl.ACTIVE_UNIFORMS); i++) {
        const name = gl.getActiveUniform(linked, i).name.replace("[0]", "");
        at[name] = gl.getUniformLocation(linked, name);
      }
      return { linked, at };
    }

    const land = program(LAND_VERTEX, LAND_FRAGMENT);
    const grass = program(GRASS_VERTEX, GRASS_FRAGMENT);
    const body = program(BODY_VERTEX, BODY_FRAGMENT);

    function buffer(data, target = gl.ARRAY_BUFFER) {
      gl.bindBuffer(target, gl.createBuffer());
      gl.bufferData(target, data, gl.STATIC_DRAW);
    }

    function attribute(index, size, stride, offset, perInstance = 0) {
      gl.enableVertexAttribArray(index);
      gl.vertexAttribPointer(index, size, gl.FLOAT, false, stride * 4, offset * 4);
      gl.vertexAttribDivisor(index, perInstance);
    }

    // fill() uploads the mesh and returns how many vertices or indices it has.
    function mesh(fill) {
      const array = gl.createVertexArray();
      gl.bindVertexArray(array);
      const count = fill();
      gl.bindVertexArray(null);
      return { array, count };
    }

    const plain = mesh(() => {
      buffer(new Float32Array([-60, -60, 60, -60, -60, 60, 60, 60]));
      attribute(0, 2, 2, 0);
      return 4;
    });

    function scatterTufts() {
      let state = 7;
      const random = () => {
        state = Math.imul(state, 48271) % 2147483647;
        return ((state >>> 0) % 1e6) / 1e6;
      };
      const list = [];
      const step = 1 / 3;
      for (let x = -FIELD_METRES; x < FIELD_METRES; x += step) {
        for (let z = -FIELD_METRES; z < FIELD_METRES; z += step) {
          const px = x + random() * step;
          const pz = z + random() * step;
          const turn = random() * 6.283;
          const size = 0.72 + random() * 0.6;
          const far = Math.hypot(px, pz);
          // Thins out with distance, where the ground's own green takes over.
          if (random() > (far - 9) / 14 && far < FIELD_METRES) list.push(px, pz, turn, size);
        }
      }
      return new Float32Array(list);
    }

    const tufts = scatterTufts();
    const field = mesh(() => {
      buffer(new Float32Array(blade.vertices));
      attribute(0, 4, 4, 0);
      buffer(new Uint16Array(blade.indices), gl.ELEMENT_ARRAY_BUFFER);
      buffer(tufts);
      attribute(1, 4, 4, 0, 1);
      return blade.indices.length;
    });

    // Balls, each stretched in the middle by h.
    function ballsMesh(balls) {
      const around = 28;
      return mesh(() => {
        const out = [];
        for (const { cx = 0, cy = 0, cz = 0, r, h = 0, squash = 1, tint } of balls) {
          const rings = [];
          for (let i = 0; i <= 16; i++) {
            const angle = -Math.PI / 2 + (Math.PI * i) / 16;
            if (i === 8 && h) rings.push([1, 0, -h / 2]);
            rings.push([Math.cos(angle), Math.sin(angle), i < 8 ? -h / 2 : h / 2]);
          }
          const vertex = (ring, j) => {
            const [wide, high, lift] = rings[ring];
            const cos = Math.cos((j / around) * Math.PI * 2);
            const sin = Math.sin((j / around) * Math.PI * 2);
            out.push(cx + wide * r * cos, cy + high * r * squash + lift, cz + wide * r * sin);
            out.push(wide * cos, high, wide * sin, ...tint);
          };
          for (let ring = 0; ring < rings.length - 1; ring++) {
            for (let j = 0; j < around; j++) {
              vertex(ring, j);
              vertex(ring + 1, j);
              vertex(ring, j + 1);
              vertex(ring, j + 1);
              vertex(ring + 1, j);
              vertex(ring + 1, j + 1);
            }
          }
        }
        buffer(new Float32Array(out));
        attribute(0, 3, 9, 0);
        attribute(1, 3, 9, 3);
        attribute(2, 3, 9, 6);
        return out.length / 9;
      });
    }

    const hero = ballsMesh(HERO);
    const beast = ballsMesh(BEAST);

    const anisotropy = gl.getExtension("EXT_texture_filter_anisotropic");

    function texture(wrap) {
      const made = gl.createTexture();
      gl.bindTexture(gl.TEXTURE_2D, made);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(4));
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, wrap);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, wrap);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
      if (anisotropy) gl.texParameterf(gl.TEXTURE_2D, anisotropy.TEXTURE_MAX_ANISOTROPY_EXT, 8);
      return made;
    }

    function upload(target, source, premultiply) {
      gl.bindTexture(gl.TEXTURE_2D, target);
      gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, premultiply);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, source);
      gl.generateMipmap(gl.TEXTURE_2D);
      dirty = true;
    }

    const blood = texture(gl.CLAMP_TO_EDGE);
    const wet = texture(gl.CLAMP_TO_EDGE);
    const soils = {};
    for (const [name, url] of Object.entries(grounds)) {
      soils[name] = texture(gl.REPEAT);
      const image = new Image();
      image.onload = () => upload(soils[name], image, false);
      image.src = url;
    }

    let camera;

    function aimCamera() {
      const aspect = canvas.width / canvas.height;
      const target = [0.7, 0.3, -0.4];
      const lens = Math.tan((65 * Math.PI) / 360) / Math.min(1, aspect * 0.85);
      const cp = Math.cos(view.pitch);
      const sp = Math.sin(view.pitch);
      const cy = Math.cos(view.yaw);
      const sy = Math.sin(view.yaw);
      const back = [sy * cp, sp, cy * cp];
      const right = [cy, 0, -sy];
      const up = [-sy * sp, cp, -cy * sp];
      const eye = target.map((t, i) => t + back[i] * view.distance);
      camera = { eye, back, right, up, lens, aspect };

      const near = 0.2;
      const far = 90;
      const depth = -(far + near) / (far - near);
      const offset = (axis) => -(axis[0] * eye[0] + axis[1] * eye[1] + axis[2] * eye[2]);
      const rows = [
        [...right, offset(right)].map((v) => v / (lens * aspect)),
        [...up, offset(up)].map((v) => v / lens),
        [...back, offset(back)].map((v) => v * depth),
        [...back, offset(back)].map((v) => -v),
      ];
      rows[2][3] -= (2 * far * near) / (far - near);
      return Float32Array.from({ length: 16 }, (_, i) => rows[i % 4][i >> 2]);
    }

    // The spot on the ground under a point on the screen, or null off the meadow.
    function groundAt(clientX, clientY) {
      const box = canvas.getBoundingClientRect();
      const { eye, back, right, up, lens, aspect } = camera;
      const x = (((clientX - box.left) / box.width) * 2 - 1) * lens * aspect;
      const y = (1 - ((clientY - box.top) / box.height) * 2) * lens;
      const ray = [0, 1, 2].map((i) => right[i] * x + up[i] * y - back[i]);
      if (ray[1] > -0.02) return null;
      const along = -eye[1] / ray[1];
      const spot = [eye[0] + ray[0] * along, eye[2] + ray[2] * along];
      return Math.hypot(...spot) < 9 ? spot : null;
    }

    function use({ linked, at }, clip) {
      gl.useProgram(linked);
      gl.uniformMatrix4fv(at.clip, false, clip);
      if (at.eye) gl.uniform3fv(at.eye, camera.eye);
      if (at.blood) gl.uniform1i(at.blood, 0);
      if (at.wet) gl.uniform1i(at.wet, 1);
      if (at.bodies) gl.uniform4fv(at.bodies, BODIES);
    }

    function draw(now) {
      const ratio = Math.min(devicePixelRatio || 1, 1.75);
      const width = Math.round(canvas.clientWidth * ratio);
      const height = Math.round(canvas.clientHeight * ratio);
      if (!width || !height) return;
      if (canvas.width !== width || canvas.height !== height) {
        canvas.width = width;
        canvas.height = height;
        dirty = true;
      }
      if (still.matches && !dirty) return;
      dirty = false;

      const clip = aimCamera();
      gl.viewport(0, 0, width, height);
      gl.clearColor(0.0667, 0.1255, 0.0918, 1);
      gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      gl.enable(gl.DEPTH_TEST);
      [blood, wet, soils[ground]].forEach((bound, unit) => {
        gl.activeTexture(gl.TEXTURE0 + unit);
        gl.bindTexture(gl.TEXTURE_2D, bound);
      });

      use(land, clip);
      gl.uniform1i(land.at.soil, 2);
      gl.uniform1f(land.at.grassy, ground === "meadow" ? 1 : 0);
      gl.bindVertexArray(plain.array);
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, plain.count);

      use(body, clip);
      [hero, beast].forEach((figure, i) => {
        gl.uniform4fv(body.at.spot, BODIES.slice(i * 4, i * 4 + 4));
        gl.bindVertexArray(figure.array);
        gl.drawArrays(gl.TRIANGLES, 0, figure.count);
      });

      if (ground === "meadow") {
        const list = new Float32Array(MOST_KILLS * 4);
        kills.forEach((kill, i) => list.set([kill.x, kill.z, kill.reach, look.flat], i * 4));
        use(grass, clip);
        gl.uniform4fv(grass.at.kills, list);
        gl.uniform1f(grass.at.time, still.matches ? 0 : now / 1000);
        gl.uniform1f(grass.at.sway, still.matches ? 0.5 : 1);
        gl.uniform1f(grass.at.dye, look.blades);
        gl.bindVertexArray(field.array);
        gl.drawElementsInstanced(gl.TRIANGLES, field.count, gl.UNSIGNED_SHORT, 0, tufts.length / 4);
      }
      gl.bindVertexArray(null);
      gl.activeTexture(gl.TEXTURE0);
    }

    function loop(now) {
      if (visible) draw(now);
      requestAnimationFrame(loop);
    }

    new IntersectionObserver((entries) => {
      visible = entries[0].isIntersecting;
      dirty = true;
    }).observe(canvas);
    requestAnimationFrame(loop);

    function moved() {
      view.pitch = Math.min(1.5, Math.max(0.16, view.pitch));
      view.distance = Math.min(16, Math.max(2.6, view.distance));
      dirty = true;
    }

    // One finger or the mouse turns the camera, two fingers zoom, and a press that did not travel is a kill.
    const TRAVEL = 6;
    const hands = new Map();
    let travelled = 0;
    let spread = 0;

    canvas.addEventListener("pointerdown", (event) => {
      hands.set(event.pointerId, [event.clientX, event.clientY]);
      if (hands.size === 1) travelled = 0;
      spread = 0;
      canvas.setPointerCapture(event.pointerId);
    });

    canvas.addEventListener("pointermove", (event) => {
      const before = hands.get(event.pointerId);
      if (!before) return;
      const dx = event.clientX - before[0];
      const dy = event.clientY - before[1];
      hands.set(event.pointerId, [event.clientX, event.clientY]);
      travelled += Math.hypot(dx, dy);

      if (hands.size === 2) {
        const [a, b] = [...hands.values()];
        const apart = Math.hypot(a[0] - b[0], a[1] - b[1]);
        if (spread) view.distance *= spread / apart;
        spread = apart;
        travelled = Infinity;
        moved();
      } else if (travelled > TRAVEL) {
        view.yaw -= dx * 0.007;
        view.pitch += dy * 0.006;
        moved();
      }
    });

    canvas.addEventListener("pointerup", (event) => {
      if (!hands.delete(event.pointerId) || travelled > TRAVEL) return;
      const spot = groundAt(event.clientX, event.clientY);
      if (spot) onKill(spot[0], spot[1]);
    });
    canvas.addEventListener("pointercancel", (event) => hands.delete(event.pointerId));

    // Only once the stage has the focus, so scrolling the page past it does not zoom.
    canvas.addEventListener(
      "wheel",
      (event) => {
        if (document.activeElement !== canvas && !event.ctrlKey) return;
        event.preventDefault();
        view.distance *= Math.exp(event.deltaY * 0.001);
        moved();
      },
      { passive: false },
    );

    const KEYS = {
      ArrowLeft: () => (view.yaw -= 0.12),
      ArrowRight: () => (view.yaw += 0.12),
      ArrowUp: () => (view.pitch += 0.08),
      ArrowDown: () => (view.pitch -= 0.08),
      "+": () => (view.distance *= 0.85),
      "-": () => (view.distance *= 1.18),
    };
    canvas.addEventListener("keydown", (event) => {
      const turn = KEYS[event.key];
      if (!turn) return;
      event.preventDefault();
      turn();
      moved();
    });

    return {
      // colour and wet are canvases that cover MAP_METRES. Wet holds roughness in red and depth in green.
      paint(colour, wetness) {
        upload(blood, colour, true);
        upload(wet, wetness, false);
      },
      // stains: { x, z, reach } each, reach being how far out the grass lies flat.
      show(stains, shown) {
        kills = stains;
        look = shown;
        dirty = true;
      },
      setGround(name) {
        ground = name;
        dirty = true;
      },
      zoom(factor) {
        view.distance *= factor;
        moved();
      },
      resetView() {
        Object.assign(view, GAME_VIEW);
        moved();
      },
    };
  }

  window.BloodStage = { create, MAP_METRES, MOST_KILLS };
})();
