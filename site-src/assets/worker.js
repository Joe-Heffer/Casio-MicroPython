// Runs one program in MicroPython (WebAssembly), away from the page's thread,
// so that the page stays responsive and Stop can end an endless loop.
import { loadMicroPython } from "./micropython/micropython.mjs";

const WIDTH = 384;
const HEIGHT = 192;
const FONT_SIZES = { small: 10, medium: 14, large: 18 };

const screen = new ImageData(WIDTH, HEIGHT);
const textCanvas = new OffscreenCanvas(WIDTH, HEIGHT);
const textContext = textCanvas.getContext("2d", { willReadFrequently: true });
let lastPost = 0;
let dirty = false;

const inRange = (x, y) => x >= 0 && x < WIDTH && y >= 0 && y < HEIGHT;

function post() {
  self.postMessage({ type: "screen", image: screen });
  lastPost = performance.now();
  dirty = false;
}

const casio = {
  clear() {
    screen.data.fill(255);
  },
  set_pixel(x, y, r, g, b) {
    if (inRange(x, y)) screen.data.set([r, g, b, 255], (y * WIDTH + x) * 4);
  },
  get_pixel(x, y) {
    if (!inRange(x, y)) return -1;
    const i = (y * WIDTH + x) * 4;
    const d = screen.data;
    return (d[i] << 16) | (d[i + 1] << 8) | d[i + 2];
  },
  draw_string(x, y, text, r, g, b, size) {
    textContext.clearRect(0, 0, WIDTH, HEIGHT);
    textContext.font = `${FONT_SIZES[size]}px sans-serif`;
    textContext.textBaseline = "top";
    textContext.fillStyle = `rgb(${r} ${g} ${b})`;
    textContext.fillText(text, x, y);
    const source = textContext.getImageData(0, 0, WIDTH, HEIGHT).data;
    const target = screen.data;
    for (let i = 0; i < source.length; i += 4) {
      const alpha = source[i + 3] / 255;
      if (!alpha) continue;
      for (let c = 0; c < 3; c++) {
        target[i + c] = source[i + c] * alpha + target[i + c] * (1 - alpha);
      }
    }
  },
  // Like the calculator, nothing is visible until show_screen() is called.
  show() {
    // Limit redraws so a program that calls this often does not flood the page.
    if (performance.now() - lastPost > 50) post();
    else dirty = true;
  },
};

self.onmessage = async ({ data: { code, inputs } }) => {
  let error = "";
  try {
    casio.clear();
    const print = (line) => self.postMessage({ type: "print", line });
    const mp = await loadMicroPython({ stdout: print, stderr: print });
    const module = await fetch(new URL("./casioplot.py", import.meta.url));
    if (!module.ok) throw new Error("could not load casioplot.py");
    mp.FS.writeFile("casioplot.py", await module.text());
    mp.registerJsModule("_screen", casio);
    mp.registerJsModule("_console", {
      read(prompt) {
        const answer = inputs.shift() ?? "";
        print(prompt + answer);
        return answer;
      },
    });
    mp.runPython(
      "import sys\nif '' not in sys.path:\n    sys.path.insert(0, '')\n" +
        "import _console\ndef input(prompt=''):\n    return _console.read(str(prompt))\n",
    );
    self.postMessage({ type: "started" });
    mp.runPython(code);
  } catch (e) {
    error = String(e.message ?? e);
  }
  if (dirty) post();
  self.postMessage({ type: "done", error });
};
