// Browser tests for local course files. Requires Node 22+ and Chrome or Edge.
import { spawn } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { mkdtemp, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import assert from "node:assert/strict";
import { setTimeout as delay } from "node:timers/promises";

const root = fileURLToPath(new URL("../", import.meta.url));
const output = join(root, ".checks");
const profile = await mkdtemp(join(tmpdir(), "html-css-course-"));
const options = [
  process.env.COURSE_CHROME,
  "C:/Program Files/Google/Chrome/Application/chrome.exe",
  "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
  "/usr/bin/google-chrome",
  "/usr/bin/chromium",
];
const executable = options.find(path => path && existsSync(path));
assert(executable, "Set COURSE_CHROME to the browser executable path.");
mkdirSync(output, { recursive: true });

const browser = spawn(executable, [
  "--headless", "--disable-gpu", "--no-first-run", "--disable-background-networking",
  "--remote-debugging-address=127.0.0.1", "--remote-debugging-port=0",
  "--user-data-dir=" + profile, "about:blank",
], { windowsHide: true, stdio: ["ignore", "ignore", "pipe"] });
let stderr = "";
browser.stderr.on("data", data => { stderr += data; });
const stopped = new Promise(done => browser.once("close", done));

async function until(action, timeout, message) {
  const deadline = Date.now() + timeout;
  while (Date.now() < deadline) {
    const value = await action();
    if (value) return value;
    await delay(50);
  }
  throw new Error(message);
}

function htmlFiles(directory) {
  if (!existsSync(directory)) return [];
  return readdirSync(directory, { withFileTypes: true }).flatMap(file => {
    const path = join(directory, file.name);
    return file.isDirectory() ? htmlFiles(path) : file.name.endsWith(".html") ? [path] : [];
  }).sort();
}

let socket;
try {
  const marker = join(profile, "DevToolsActivePort");
  const port = await until(() => existsSync(marker) && readFileSync(marker, "utf8").split("\n")[0],
    10000, "Chrome did not expose its local test connection.");
  const portUrl = "http://127.0.0.1:" + port;
  const version = await (await fetch(portUrl + "/json/version")).json();
  const [page] = await (await fetch(portUrl + "/json/list")).json();
  await new Promise((done, reject) => {
    socket = new WebSocket(page.webSocketDebuggerUrl);
    socket.addEventListener("open", done, { once: true });
    socket.addEventListener("error", reject, { once: true });
  });

  let sequence = 0;
  const pending = new Map();
  const errors = [];
  socket.addEventListener("message", event => {
    const result = JSON.parse(event.data);
    if (result.id) {
      const handler = pending.get(result.id);
      if (handler) handler(result);
    }
    if (result.method === "Runtime.exceptionThrown") errors.push(result.params.exceptionDetails.text);
    if (result.method === "Log.entryAdded" && result.params.entry.level === "error") {
      errors.push(result.params.entry.text);
    }
    if (result.method === "Network.loadingFailed" && !result.params.canceled) {
      errors.push(result.params.errorText);
    }
  });

  function cdp(method, params = {}) {
    return new Promise((done, reject) => {
      const id = ++sequence;
      const timer = setTimeout(() => {
        pending.delete(id);
        reject(new Error("Browser timeout in " + method));
      }, 5000);
      pending.set(id, message => {
        clearTimeout(timer);
        pending.delete(id);
        if (message.error) reject(new Error(method + " " + JSON.stringify(message.error)));
        else done(message.result);
      });
      socket.send(JSON.stringify({ id, method, params }));
    });
  }

  async function evaluate(expression) {
    const response = await cdp("Runtime.evaluate", { expression, returnByValue: true });
    if (response.exceptionDetails) throw new Error(response.exceptionDetails.exception.description);
    return response.result.value;
  }

  await Promise.all(["Page.enable", "Runtime.enable", "Log.enable", "Network.enable"].map(method => cdp(method)));

  async function size(width, height = 800) {
    await cdp("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: 1, mobile: false });
    assert.equal(await evaluate("innerWidth"), width);
  }

  async function open(path) {
    const url = pathToFileURL(resolve(root, path)).href;
    const navigation = await cdp("Page.navigate", { url });
    assert(!navigation.errorText, url + " " + navigation.errorText);
    await until(() => evaluate("location.href === " + JSON.stringify(url) + " && document.readyState === 'complete'"),
      5000, "Page did not finish loading " + url);
  }

  async function openDemo(identifier, privatePage = false) {
    const parent = privatePage ? "instructor-private/solutions/" : "examples/";
    await open(parent + identifier + "/index.html");
  }

  const value = (selector, property) => evaluate(
    "getComputedStyle(document.querySelector(" + JSON.stringify(selector) + "))[" + JSON.stringify(property) + "]"
  );
  const bounds = (selector, field) => evaluate(
    "document.querySelector(" + JSON.stringify(selector) + ").getBoundingClientRect()[" + JSON.stringify(field) + "]"
  );
  const tracks = selector => value(selector, "gridTemplateColumns").then(text => text.split(" "));
  const noOverflow = () => evaluate("document.documentElement.scrollWidth === document.documentElement.clientWidth");

  async function screenshot(name) {
    const { data } = await cdp("Page.captureScreenshot", { format: "png" });
    writeFileSync(join(output, name + ".png"), Buffer.from(data, "base64"));
  }

  async function pressTab() {
    await cdp("Input.dispatchKeyEvent", { type: "keyDown", key: "Tab", code: "Tab", windowsVirtualKeyCode: 9 });
    await cdp("Input.dispatchKeyEvent", { type: "keyUp", key: "Tab", code: "Tab", windowsVirtualKeyCode: 9 });
  }

  async function click(selector) {
    const x = await bounds(selector, "x") + 5;
    const y = await bounds(selector, "y") + 5;
    await cdp("Input.dispatchMouseEvent", { type: "mousePressed", x, y, button: "left", clickCount: 1 });
    await cdp("Input.dispatchMouseEvent", { type: "mouseReleased", x, y, button: "left", clickCount: 1 });
  }

  const parentPaths = ["examples", "instructor-private/solutions"];
  const files = parentPaths.flatMap(folder => htmlFiles(join(root, folder)));
  await size(1024);
  for (const path of files) {
    const begin = errors.length;
    await open(path);
    const actual = await evaluate("({title:document.title,images:[...document.images].every(i=>i.complete&&i.naturalWidth>0)," +
      "styles:[...document.querySelectorAll('link[rel=stylesheet]')].every(link=>Boolean(link.sheet)),body:!!document.body.innerText.trim()})");
    assert(actual.title && actual.images && actual.styles && actual.body, path + " " + JSON.stringify(actual));
    assert.deepEqual(errors.slice(begin), [], path);
  }

  const results = [];
  async function test(name, action) {
    await action();
    results.push(name);
    console.log("PASS " + name);
  }

  await test("Relative navigation and return", async () => {
    await openDemo("01-html-basics");
    await click("a");
    await until(() => evaluate("location.pathname.endsWith('/hours.html')"), 5000, "Hours link did not open");
    assert.equal(await evaluate("document.title"), "Opening hours");
    await click("a");
    await until(() => evaluate("location.pathname.endsWith('/index.html')"), 5000, "Return link did not open");
  });

  await test("Class and type selector precedence", async () => {
    await openDemo("02-css-basics", true);
    assert.equal(await value(".primary", "backgroundColor"), "rgb(35, 107, 87)");
    assert.equal(await value(".pill", "borderTopLeftRadius"), "999px");
    assert.equal(await value(".map", "borderTopLeftRadius"), "7px");
  });

  await test("Hover shadow and reduced motion", async () => {
    await openDemo("03-interaction-states");
    const selector = ".trail";
    assert.equal(await value(selector, "boxShadow"), "none");
    await pressTab();
    assert.equal(await evaluate("document.activeElement.className"), "trail");
    assert.equal(await value(selector, "outlineStyle"), "solid");
    await cdp("Input.dispatchMouseEvent", { type: "mouseMoved", x: await bounds(selector, "x") + 4,
      y: await bounds(selector, "y") + 4 });
    await until(async () => await value(selector, "boxShadow") !== "none", 1000, "Hover shadow missing");
    await cdp("Emulation.setEmulatedMedia", { features: [{ name: "prefers-reduced-motion", value: "reduce" }] });
    assert.equal(await value(selector, "transitionDuration"), "0s");
    await cdp("Emulation.setEmulatedMedia", { features: [] });
  });

  await test("Content box and border box widths", async () => {
    await openDemo("04-box-model");
    assert.equal(await bounds(".content", "width"), 188);
    assert.equal(await bounds(".border", "width"), 160);
    assert.equal(await bounds(".content", "top"), await bounds(".border", "top"));
    await openDemo("04-box-model", true);
    assert.equal(await bounds(".content", "width"), 200);
    assert.equal(await value(".tag", "marginRight"), "24px");
  });

  await test("Label activation and narrow input sizing", async () => {
    await size(320);
    await openDemo("07-images-and-inputs");
    await click("label");
    assert.equal(await evaluate("document.activeElement.id"), "query");
    await cdp("Input.insertText", { text: "Pine Loop" });
    assert.equal(await evaluate("document.getElementById('query').value"), "Pine Loop");
    assert(await noOverflow());
    assert.equal(await value(".photo", "objectFit"), "cover");
    await openDemo("07-images-and-inputs", true);
    assert.equal(await value(".photo", "objectFit"), "contain");
    assert(await noOverflow());
  });

  await test("Grid widths, gaps and narrow tracks", async () => {
    await size(1024);
    await openDemo("11-css-grid");
    assert.deepEqual(await tracks(".resources"), ["196px", "392px"]);
    await screenshot("grid-1024x800");
    await size(360, 780);
    assert.equal((await tracks(".resources")).length, 1);
    assert(await noOverflow());
    await screenshot("grid-360x780");
    await size(1024);
    await openDemo("11-css-grid", true);
    assert.deepEqual(await tracks(".resources"), ["294px", "294px"]);
    assert.equal(await bounds(".wide", "width"), 600);
    assert.equal(await value(".resources", "rowGap"), "20px");
  });

  await test("Flex sizing and nested layout", async () => {
    await size(1024);
    await openDemo("12-flexbox");
    const wide = await bounds(".search", "width");
    const action = await bounds(".action", "width");
    await size(400);
    assert(await bounds(".search", "width") < wide);
    assert.equal(await bounds(".action", "width"), action);
    assert.equal(await bounds(".identity", "width"), 96);
    await size(1024);
    await openDemo("12-flexbox", true);
    assert.equal(await bounds(".search", "width"), wide - 28);
    await size(320);
    await openDemo("13-nested-flexbox", true);
    assert(await noOverflow());
    assert.equal(await bounds(".badge", "width"), 40);
    assert.equal(await bounds(".message:last-child h2", "top"), await bounds(".message:last-child time", "top"));
  });

  await test("Fixed header and visible anchor target", async () => {
    await size(1024, 600);
    await openDemo("14-fixed-position");
    const bottom = await bounds(".bar", "bottom");
    await click(".bar a");
    assert(await evaluate("scrollY > 0"));
    assert.equal(await bounds(".bar", "top"), 0);
    assert(await bounds("#reading", "top") > bottom);
    await openDemo("14-fixed-position", true);
    assert.equal(await value(".rail", "position"), "fixed");
    await size(360, 780);
    assert.equal(await value(".rail", "position"), "static");
  });

  await test("Absolute badge uses its cover coordinates", async () => {
    await openDemo("15-absolute-position");
    assert.equal(await bounds(".cover", "right") - await bounds(".length", "right"), 8);
    assert.equal(await bounds(".cover", "bottom") - await bounds(".length", "bottom"), 8);
    await evaluate("document.querySelector('.cover').style.position='static'");
    assert.notEqual(await bounds(".cover", "right") - await bounds(".length", "right"), 8);
    await openDemo("15-absolute-position", true);
    assert.equal(await bounds(".cover", "right") - await bounds(".new", "right"), 12);
  });

  await test("Catalog reflow and keyboard tooltip", async () => {
    for (const [width, height, expected] of [[1024, 800, 3], [700, 800, 2], [360, 780, 1]]) {
      await size(width, height);
      await openDemo("16-catalog-project");
      assert.equal((await tracks(".gallery")).length, expected);
      assert(await noOverflow());
      if (width !== 700) await screenshot("catalog-" + width + "x" + height);
    }
    assert.equal(await value(".tip", "display"), "none");
    for (let i = 0; i < 3; i++) await pressTab();
    assert.equal(await evaluate("document.activeElement.textContent"), "Help");
    assert.equal(await value(".tip", "display"), "block");
    assert(await bounds(".tip", "left") >= 0);
    assert(await bounds(".tip", "top") >= await bounds(".search input", "bottom"));
    await screenshot("catalog-360x780-keyboard-tooltip");
    await openDemo("16-catalog-project", true);
    assert.equal(await value(".gallery", "rowGap"), "22px");
    assert.equal(await evaluate("document.querySelectorAll('.gallery article').length"), 4);
  });

  await test("Media breakpoint, inherited color, and specificity", async () => {
    await openDemo("17-responsive-and-cascade");
    await size(679);
    assert.equal((await tracks(".notes")).length, 1);
    await size(680);
    assert.equal((await tracks(".notes")).length, 2);
    assert.equal(await value(".priority p", "color"), "rgb(115, 45, 18)");
    assert.equal(await value(".notes article:first-child p", "color"), "rgb(40, 76, 62)");
    await openDemo("17-responsive-and-cascade", true);
    await size(759);
    assert.equal((await tracks(".notes")).length, 1);
    await size(760);
    assert.equal((await tracks(".notes")).length, 2);
    assert.equal(await value(".briefing", "paddingRight"), "44px");
  });

  assert.deepEqual(errors, [], "Browser and resource errors");
  const report = { browser: version.Browser, platform: process.platform, htmlPages: files.length, checks: results,
    primaryViewports: ["1024x800", "700x800", "360x780"], deviceScaleFactor: 1,
    additionalWidths: [320, 400, 679, 680, 759, 760], errorCount: errors.length };
  writeFileSync(join(output, "browser-results.json"), JSON.stringify(report, null, 2) + "\n");
  console.log(JSON.stringify(report));
} catch (error) {
  if (stderr) console.error(stderr.slice(0, 1400));
  throw error;
} finally {
  socket?.close();
  browser.kill();
  await stopped;
  await rm(profile, { recursive: true, force: true, maxRetries: 6, retryDelay: 100 });
}
