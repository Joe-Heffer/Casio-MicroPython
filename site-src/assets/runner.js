// Page controls for the web runner. The program itself runs in worker.js.
const byId = (id) => document.getElementById(id);
const code = byId("code");
const select = byId("program");
const runButton = byId("run");
const stopButton = byId("stop");
const status = byId("status");
const output = byId("console");
const context = byId("screen").getContext("2d");
const workerUrl = new URL("./worker.js", import.meta.url);
let worker = null;

function finish(message) {
  worker?.terminate();
  worker = null;
  runButton.disabled = false;
  stopButton.disabled = true;
  status.textContent = message;
}

// The same limits as tools/check_programs.py, shown as warnings.
function check() {
  const lines = code.value.replace(/\n$/, "").split("\n");
  const found = [];
  if (lines.length > 300) found.push(`${lines.length} lines: the calculator allows 300.`);
  lines.forEach((line, i) => {
    if (line.length > 255) found.push(`Line ${i + 1} is over 255 characters.`);
    if (/[^\x00-\x7f]/.test(line)) found.push(`Line ${i + 1} is not plain ASCII.`);
    if (/(^|[^\w'"])(f|rf|fr)["']/i.test(line)) {
      found.push(`Line ${i + 1} looks like an f-string, which the calculator does not support.`);
    }
  });
  byId("warnings").replaceChildren(
    ...found.slice(0, 10).map((text) => Object.assign(document.createElement("li"), { textContent: text })),
  );
}

function setCode(text) {
  code.value = text.replace(/\r\n?/g, "\n");
  check();
}

async function loadProgram(name) {
  const response = await fetch(new URL(`../programs/${name}/${name}.py`, import.meta.url));
  if (!response.ok) throw new Error(`could not load ${name}`);
  setCode(await response.text());
}

function run() {
  finish("Loading MicroPython...");
  runButton.disabled = true;
  stopButton.disabled = false;
  output.textContent = "";
  context.clearRect(0, 0, 384, 192);
  worker = new Worker(workerUrl, { type: "module" });
  worker.onmessage = ({ data }) => {
    if (data.type === "screen") context.putImageData(data.image, 0, 0);
    else if (data.type === "started") status.textContent = "Running...";
    else if (data.type === "print") output.textContent = (output.textContent + data.line + "\n").slice(-20000);
    else {
      if (data.error) output.textContent += data.error;
      finish(data.error ? "Stopped with an error." : "Finished.");
    }
  };
  worker.onerror = () => finish("The runner could not start.");
  worker.postMessage({ code: code.value, inputs: byId("inputs").value.split("\n") });
}

runButton.addEventListener("click", run);
stopButton.addEventListener("click", () => finish("Stopped."));
code.addEventListener("input", check);
select.addEventListener("change", () => loadProgram(select.value).catch((e) => (status.textContent = e.message)));
byId("file").addEventListener("change", async ({ target }) => {
  if (target.files[0]) setCode(await target.files[0].text());
});

try {
  const names = await (await fetch(new URL("./programs.json", import.meta.url))).json();
  select.replaceChildren(...names.map((name) => new Option(name)));
  // try/?program=name opens that program.
  const wanted = new URLSearchParams(location.search).get("program");
  if (names.includes(wanted)) select.value = wanted;
  await loadProgram(select.value);
} catch (e) {
  status.textContent = `Could not load the programs: ${e.message}`;
}
