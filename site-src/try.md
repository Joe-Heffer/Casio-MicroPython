# Try it in your browser

Run the programs from this repository, or your own code, on a simulated 384 × 192 `casioplot` screen. Everything runs on your own computer and nothing is uploaded.

<div id="runner">
  <p class="runner-row">
    <label for="program">Program</label>
    <select id="program"></select>
    <label for="file">or open a file</label>
    <input id="file" type="file" accept=".py">
  </p>
  <label for="code">Code (you can edit it)</label>
  <textarea id="code" rows="18" spellcheck="false" autocapitalize="off" autocomplete="off"></textarea>
  <ul id="warnings"></ul>
  <label for="inputs">Answers for <code>input()</code>, one per line (blank means the default)</label>
  <textarea id="inputs" rows="2"></textarea>
  <p class="runner-row">
    <button id="run" type="button" class="md-button md-button--primary">Run</button>
    <button id="stop" type="button" class="md-button" disabled>Stop</button>
    <span id="status" role="status"></span>
  </p>
  <canvas id="screen" width="384" height="192" role="img" aria-label="Calculator screen output"></canvas>
  <pre id="console" aria-label="Program output"></pre>
</div>

## What this is not

This is a quick way to see what a program draws. It is **not** a calculator emulator:

* It runs MicroPython 1.29, not the calculator's 1.9.4, so newer syntax such as f-strings works here but not on the calculator.
* Speed and memory are nothing like the real device.
* Text is drawn with your browser's font, so its size and position are approximate.
* Keys cannot be read. `getkey()` always reports BACK, so a game draws its first screen and quits.
* Only `casioplot`, `math` and `random` work. `turtle` and `matplotlib.pyplot` do not.

For something closer to the device, Casio offers an [fx-CG100 emulator on ClassPad.net](https://edu.casio.com/intl/calculators/graphing/fx-cg100/). It may need a licence code, and this project has not yet tried it. Always test on the emulator or the calculator before you share a program.
