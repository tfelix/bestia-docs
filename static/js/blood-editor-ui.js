// The controls of the blood editor. The mixing lives in blood-splat.js, the 3D view in blood-editor-stage.js.
(function () {
  "use strict";

  const root = document.getElementById("blood-editor");
  if (!root) return;

  const STORAGE_KEY = "blood-editor";
  // Real hours until the level of a death (220 of 255) has faded below what the client draws (16). A full 255
  // takes 40 hours: `ground-blood` in the zone server's application.yml.
  const LIFE_HOURS = 32;
  const SHAPES_KEPT = 24;
  const STAIN_PIXELS = 512;
  const MAP_PIXELS = 2048;

  // How far out the grass lies flat, as a share of the pool's width.
  const FLAT_REACH = 0.72;

  const { MAP_METRES, MOST_KILLS } = window.BloodStage;
  const SCALE = MAP_PIXELS / MAP_METRES;

  // "wet" is what the client ships in blood_look.tres.
  const PRESETS = {
    wet: {
      size: 2, spread: 0.55, spray: 0.1, layers: 3, drops: 34, masks: "shreds", soft: 0.25,
      rim: 0.65, core: 0.7, opacity: 0.97, gloss: 0.4, fresh: "#c2211e", dry: "#3d130d", blades: 0.45, flat: 0.7,
    },
    comic: {
      size: 2.2, spread: 0.3, spray: 0, layers: 1, drops: 10, masks: "splashes", soft: 0,
      rim: 0.75, core: 0.2, opacity: 1, gloss: 0.2, fresh: "#960e0b", dry: "#57160f", blades: 0.85, flat: 0.35,
    },
    battlefield: {
      size: 2.6, spread: 1, spray: 0.75, layers: 5, drops: 90, masks: "shreds", soft: 0.1,
      rim: 0.55, core: 0.7, opacity: 1, gloss: 0.5, fresh: "#8c0a07", dry: "#3a100b", blades: 1, flat: 0.85,
    },
  };

  // The order of the client's BloodMasks enum.
  const MASKS = ["splashes", "round", "shreds"];

  const START = {
    preset: "wet",
    look: PRESETS.wet,
    age: 0,
    ground: "meadow",
    nextSeed: 4,
    kills: [
      { x: 1.7, z: 0.9, seed: 1 },
      { x: -3, z: -2.2, seed: 2 },
      { x: 1.2, z: -5.4, seed: 3 },
    ],
  };

  const find = (name) => root.querySelector("[data-be='" + name + "']");
  const group = (name) => Array.from(root.querySelectorAll("[data-be='" + name + "'] button"));
  const fields = Array.from(root.querySelectorAll("[data-look]"));

  let state = load();
  let stage = null;
  let atlas = null;
  let playing = 0;
  let repaintDue = false;
  const shapes = new Map();

  const colourMap = canvas(MAP_PIXELS);
  const wetMap = canvas(MAP_PIXELS);

  function canvas(size) {
    return Object.assign(document.createElement("canvas"), { width: size, height: size });
  }

  function load() {
    let saved = null;
    try {
      saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    } catch {
      // Without storage the editor starts afresh.
    }
    const known = saved && PRESETS[saved.preset] ? saved : {};
    const merged = { ...structuredClone(START), ...known };
    merged.look = { ...PRESETS[merged.preset], ...merged.look };
    return merged;
  }

  function save() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch {
      // See load().
    }
  }

  function shapeOf(look, seed, pixels) {
    const key = [
      seed, pixels, look.size, look.spread, look.spray, look.layers, look.drops, look.masks, look.soft,
    ].join();
    if (!shapes.has(key)) {
      if (shapes.size >= SHAPES_KEPT) shapes.clear();
      shapes.set(key, window.BloodSplat.shape(atlas, look, seed, pixels));
    }
    return shapes.get(key);
  }

  // One stain as two canvases: its colour, and its roughness (red) with its depth (green).
  function paintStain(look, seed, age, pixels) {
    const form = shapeOf(look, seed, pixels);
    const { rgba, rough } = window.BloodSplat.colour(form, look, age);
    const wetness = new Uint8ClampedArray(pixels * pixels * 4);
    for (let i = 0; i < pixels * pixels; i++) {
      if (!rgba[i * 4 + 3]) continue;
      wetness[i * 4] = rough[i];
      wetness[i * 4 + 1] = form.depth[i] * 255;
      wetness[i * 4 + 3] = 255;
    }
    const colour = canvas(pixels);
    const wet = canvas(pixels);
    colour.getContext("2d").putImageData(new ImageData(rgba, pixels, pixels), 0, 0);
    wet.getContext("2d").putImageData(new ImageData(wetness, pixels, pixels), 0, 0);
    return { colour, wet };
  }

  function repaint() {
    if (!stage || !atlas) return;
    const colourInk = colourMap.getContext("2d");
    const wetInk = wetMap.getContext("2d");
    colourInk.clearRect(0, 0, MAP_PIXELS, MAP_PIXELS);
    wetInk.fillStyle = "#ff0000"; // Fully rough and flat.
    wetInk.fillRect(0, 0, MAP_PIXELS, MAP_PIXELS);

    const side = window.BloodSplat.extent(state.look) * SCALE;
    for (const kill of state.kills) {
      const { colour, wet } = paintStain(state.look, kill.seed, state.age / LIFE_HOURS, STAIN_PIXELS);
      const x = (kill.x + MAP_METRES / 2) * SCALE - side / 2;
      const y = (kill.z + MAP_METRES / 2) * SCALE - side / 2;
      colourInk.drawImage(colour, x, y, side, side);
      wetInk.drawImage(wet, x, y, side, side);
    }

    stage.paint(colourMap, wetMap);
    stage.show(
      state.kills.map((kill) => ({ x: kill.x, z: kill.z, reach: state.look.size * FLAT_REACH })),
      state.look,
    );
  }

  function repaintSoon() {
    if (repaintDue) return;
    repaintDue = true;
    requestAnimationFrame(() => {
      repaintDue = false;
      repaint();
    });
  }

  function godotColour(hex) {
    const share = (at) => Number((parseInt(hex.slice(at, at + 2), 16) / 255).toFixed(4));
    return "Color(" + [share(1), share(3), share(5), 1].join(", ") + ")";
  }

  const godotFloat = (value) => (Number.isInteger(value) ? value.toFixed(1) : String(value));

  // The properties as Godot writes them into blood_look.tres.
  function resourceText(look) {
    return [
      "Masks = " + MASKS.indexOf(look.masks),
      "Size = " + godotFloat(look.size),
      "Spread = " + godotFloat(look.spread),
      "Spray = " + godotFloat(look.spray),
      "Layers = " + look.layers,
      "Drops = " + look.drops,
      "Soft = " + godotFloat(look.soft),
      "Fresh = " + godotColour(look.fresh),
      "Dry = " + godotColour(look.dry),
      "Core = " + godotFloat(look.core),
      "Rim = " + godotFloat(look.rim),
      "Opacity = " + godotFloat(look.opacity),
      "Gloss = " + godotFloat(look.gloss),
      "Blades = " + godotFloat(look.blades),
      "Flat = " + godotFloat(look.flat),
    ].join("\n");
  }

  function shownValue(field, value) {
    if (field.dataset.unit === "m") return value.toFixed(1) + " m";
    if (field.dataset.unit === "count") return String(value);
    return value.toFixed(2);
  }

  function shownAge() {
    if (state.age < 0.5) return "fresh";
    if (state.age >= LIFE_HOURS) return "gone";
    return state.age + " h";
  }

  const press = (name, value) =>
    group(name).forEach((button) => button.setAttribute("aria-pressed", String(button.value === value)));

  function change() {
    for (const field of fields) {
      const value = state.look[field.dataset.look];
      field.value = value;
      if (field.type === "range") field.nextElementSibling.textContent = shownValue(field, value);
    }
    press("presets", state.preset);
    press("masks", state.look.masks);
    press("grounds", state.ground);
    find("age").value = state.age;
    find("age-shown").textContent = shownAge();
    find("values").textContent = resourceText(state.look);
    save();
    repaintSoon();
  }

  function onPick(name, pick) {
    find(name).addEventListener("click", (event) => {
      const button = event.target.closest("button");
      if (!button) return;
      pick(button.value);
      change();
    });
  }

  function onPress(name, act) {
    find(name).addEventListener("click", act);
  }

  function stopPlaying() {
    clearInterval(playing);
    playing = 0;
    find("play").textContent = "Play ageing";
  }

  function togglePlaying() {
    if (playing) {
      stopPlaying();
      return;
    }
    if (state.age >= LIFE_HOURS) state.age = 0;
    find("play").textContent = "Stop";
    playing = setInterval(() => {
      state.age = Math.min(LIFE_HOURS, state.age + 0.5);
      if (state.age >= LIFE_HOURS) stopPlaying();
      change();
    }, 110);
  }

  async function copyValues() {
    const button = find("copy");
    try {
      await navigator.clipboard.writeText(find("values").textContent);
      button.textContent = "Copied";
    } catch {
      getSelection().selectAllChildren(find("values"));
      button.textContent = "Selected, copy it by hand";
    }
    setTimeout(() => (button.textContent = "Copy values"), 1800);
  }

  function addKill(x, z) {
    state.kills.push({ x, z, seed: state.nextSeed++ });
    if (state.kills.length > MOST_KILLS) state.kills.shift();
    change();
  }

  for (const field of fields) {
    field.addEventListener("input", () => {
      state.look[field.dataset.look] = field.type === "color" ? field.value : Number(field.value);
      change();
    });
  }

  onPick("presets", (name) => {
    state.preset = name;
    state.look = { ...PRESETS[name] };
  });
  onPick("masks", (name) => (state.look.masks = name));
  onPick("grounds", (name) => {
    state.ground = name;
    if (stage) stage.setGround(name);
  });
  onPress("undo", () => {
    state.kills.pop();
    change();
  });
  onPress("clear", () => {
    state.kills = [];
    change();
  });
  onPress("reroll", () => {
    for (const kill of state.kills) kill.seed = state.nextSeed++;
    change();
  });
  onPress("reset-view", () => stage && stage.resetView());
  onPress("zoom-in", () => stage && stage.zoom(0.8));
  onPress("zoom-out", () => stage && stage.zoom(1.25));
  onPress("play", togglePlaying);
  onPress("copy", copyValues);
  find("age").addEventListener("input", (event) => {
    stopPlaying();
    state.age = Number(event.target.value);
    change();
  });

  function loadImage(url) {
    return new Promise((resolve, reject) => {
      const image = new Image();
      image.onload = () => resolve(image);
      image.onerror = () => reject(new Error("could not load " + url));
      image.src = url;
    });
  }

  function readAtlas(image) {
    const ink = Object.assign(document.createElement("canvas"), {
      width: image.width,
      height: image.height,
    }).getContext("2d", { willReadFrequently: true });
    ink.drawImage(image, 0, 0);
    const pixels = ink.getImageData(0, 0, image.width, image.height).data;
    return Uint8Array.from({ length: image.width * image.height }, (_, i) => pixels[i * 4]);
  }

  async function start() {
    const base = root.dataset.assets;
    const [masks, blade] = await Promise.all([
      loadImage(base + "splat_masks.png"),
      fetch(base + "blade.json").then((answer) => answer.json()),
    ]);
    atlas = readAtlas(masks);

    const grounds = Object.fromEntries(group("grounds").map(({ value }) => [value, base + value + ".jpg"]));
    stage = window.BloodStage.create(find("stage"), grounds, blade, addKill);
    if (!stage) throw new Error("no WebGL 2");
    stage.setGround(state.ground);
    change();
  }

  change();
  start().catch((error) => {
    console.error(error);
    find("lost").hidden = false;
  });
})();
