// MkDocs adds this to every page; only the Try it page needs the runner.
if (document.getElementById("runner")) await import("./runner.js");
