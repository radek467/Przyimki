// Minimal Chrome DevTools Protocol driver for browser checks (no dependencies, Node 22+).
const { spawn } = require("child_process");
const fs = require("fs");
const os = require("os");
const path = require("path");

const CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe";

async function launch(opts = {}) {
  const port = 9300 + Math.floor(Math.random() * 500);
  const dir = opts.userDir || fs.mkdtempSync(path.join(os.tmpdir(), "cdp-"));
  const proc = spawn(CHROME, [
    "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
    "--remote-debugging-port=" + port, "--user-data-dir=" + dir,
    "--window-size=" + (opts.width || 1100) + "," + (opts.height || 900), "about:blank",
  ], { stdio: "ignore" });
  let list;
  for (let i = 0; i < 50; i++) {
    try { list = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); if (list.length) break; } catch (e) {}
    await new Promise(r => setTimeout(r, 200));
  }
  const page = list.find(t => t.type === "page");
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise(r => ws.addEventListener("open", r));
  let id = 0; const pending = {}; const events = [];
  ws.addEventListener("message", ev => {
    const m = JSON.parse(ev.data);
    if (m.id && pending[m.id]) { pending[m.id](m); delete pending[m.id]; }
    else if (m.method) events.push(m);
  });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
  await send("Runtime.enable"); await send("Page.enable"); await send("Network.enable"); await send("Log.enable");
  const api = {
    events, send,
    async goto(url) { await send("Page.navigate", { url }); await api.sleep(600); },
    async eval(expr) {
      const r = await send("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true });
      if (r.result && r.result.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails).slice(0, 500));
      return r.result && r.result.result ? r.result.result.value : undefined;
    },
    async key(k) {
      const codes = { Enter: 13, Escape: 27 };
      const base = { key: k, code: k.length === 1 ? "Key" + k.toUpperCase() : k, windowsVirtualKeyCode: codes[k] || k.toUpperCase().charCodeAt(0) };
      await send("Input.dispatchKeyEvent", { type: "keyDown", ...base, text: k === "Enter" ? "\r" : (k.length === 1 ? k : undefined) });
      await send("Input.dispatchKeyEvent", { type: "keyUp", ...base });
      await api.sleep(60);
    },
    async type(t) { await send("Input.insertText", { text: t }); await api.sleep(30); },
    async shot(file, full) {
      const r = await send("Page.captureScreenshot", { format: "png", captureBeyondViewport: !!full });
      fs.writeFileSync(file, Buffer.from(r.result.data, "base64"));
    },
    async width(w, h) { await send("Emulation.setDeviceMetricsOverride", { width: w, height: h || 800, deviceScaleFactor: 1, mobile: w < 600 }); },
    sleep(ms) { return new Promise(r => setTimeout(r, ms)); },
    close() { try { ws.close(); } catch (e) {} proc.kill(); },
  };
  return api;
}
module.exports = { launch };
