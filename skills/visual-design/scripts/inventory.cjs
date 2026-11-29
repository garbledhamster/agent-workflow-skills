#!/usr/bin/env node
"use strict";
const fs = require("node:fs/promises");
const path = require("node:path");
const inspectSurface = require("./inventory-surface.cjs");

const help = `node scripts/inventory.cjs --entry URL --plan plan.json --out NEW_DIRECTORY [--channel msedge|chrome|chromium]
Use a disposable loopback web app. The runner visits visible links and only performs actions you write into the plan.
Install Playwright 1.49+ and a supported Chromium browser. See references/software.md.`;

function argumentsFor(argv) {
  const options = {};
  for (let i = 0; i < argv.length; i += 2) {
    if (!["--entry", "--plan", "--out", "--channel"].includes(argv[i]) || !argv[i + 1]) throw Error(help);
    options[argv[i].slice(2)] = argv[i + 1];
  }
  if (!options.entry || !options.plan || !options.out) throw Error(help);
  return options;
}

async function main() {
  if (process.argv.includes("--help")) { console.log(help); return; }
  const options = argumentsFor(process.argv.slice(2));
  const entry = new URL(options.entry);
  if (!["127.0.0.1", "[::1]"].includes(entry.hostname) || entry.protocol !== "http:" || entry.username || entry.password) {
    throw Error("Use an HTTP loopback IP address with a disposable local application.");
  }
  const plan = JSON.parse(await fs.readFile(options.plan, "utf8"));
  const prefix = plan.pathPrefix;
  if (typeof prefix !== "string" || !prefix.startsWith("/") || !prefix.endsWith("/") || !entry.pathname.startsWith(prefix)) {
    throw Error("Set pathPrefix to an absolute directory containing the entry and its assets, ending in '/'.");
  }
  const maxRoutes = plan.maxRoutes ?? 8;
  if (!Number.isInteger(maxRoutes) || maxRoutes < 1 || maxRoutes > 32) throw Error("Choose maxRoutes between 1 and 32.");
  const routeKey = (url) => url.pathname + url.search + url.hash;
  const key = (url) => routeKey(new URL(url));
  const resolve = (relative) => relative === "$entry" ? entry : new URL(relative, entry);
  const inScope = (url) => url.origin === entry.origin && url.pathname.startsWith(prefix) && !url.username && !url.password;
  if (plan.routes && (!Array.isArray(plan.routes) || plan.routes.some((r) => typeof r !== "string" || !inScope(resolve(r))))) {
    throw Error("Every declared route must belong to the local origin and path prefix.");
  }
  const routes = plan.routes && new Set([key(entry), ...plan.routes.map((r) => routeKey(resolve(r)))]);
  const permittedPage = (url) => inScope(url) && (!routes || routes.has(routeKey(url)));
  const permittedDocument = (url) => permittedPage(url) || (routes && inScope(url) && [...routes].some((r) => r.split("#")[0] === url.pathname + url.search));
  const recipes = plan.states || [];
  const ids = new Set();
  if (!Array.isArray(recipes) || recipes.length > 24) throw Error("Provide at most 24 explicit state recipes.");
  const channel = options.channel || "chrome";
  if (!["chrome", "msedge", "chromium"].includes(channel)) throw Error("Choose chrome, msedge or chromium.");
  for (const recipe of recipes) {
    if (!/^[a-z][a-z0-9-]{0,55}$/.test(recipe.id) || ids.has(recipe.id)) throw Error("Use distinct, short lowercase state IDs.");
    ids.add(recipe.id);
    if (!Array.isArray(recipe.steps) || recipe.steps.length > 24 || !recipe.expect?.selector || !recipe.expect?.route) {
      throw Error("Every state needs bounded steps, an expected route and a visible selector.");
    }
    if (recipe.profiles && (!Array.isArray(recipe.profiles) || !recipe.profiles.length || recipe.profiles.some((p) => !["desktop", "narrow"].includes(p)))) {
      throw Error("State profiles must name desktop or narrow.");
    }
    if (!permittedPage(resolve(recipe.expect.route))) throw Error("The expected state route is outside the declared scope.");
    for (const step of recipe.steps) {
      if (!["tab", "key", "focusIs", "activate", "fill", "hover"].includes(step.do)) throw Error("Unknown state step " + step.do);
      if (step.do === "key" && !["Enter", "Space", "Escape", "ArrowDown", "ArrowUp", "ArrowRight", "ArrowLeft"].includes(step.key)) throw Error("Unsupported key.");
      if (["focusIs", "activate", "fill", "hover"].includes(step.do) && !step.selector) throw Error("State step requires a selector.");
      if (step.do === "fill" && typeof step.value !== "string") throw Error("Fill requires a string.");
    }
  }

  let chromium;
  try { ({ chromium } = require(process.env.VISUAL_DESIGN_PLAYWRIGHT || "playwright")); }
  catch { throw Error("Playwright unavailable. Install playwright or set VISUAL_DESIGN_PLAYWRIGHT to an existing Playwright module."); }
  const out = path.resolve(options.out);
  await fs.mkdir(path.dirname(out), { recursive: true });
  await fs.mkdir(out); // An existing run is evidence. Never overwrite it.
  const browser = await chromium.launch({ channel, headless: true, chromiumSandbox: true });
  const profiles = [
    { name: "desktop", viewport: { width: 1280, height: 800 }, hasTouch: false },
    { name: "narrow", viewport: { width: 390, height: 844 }, hasTouch: true }
  ];
  const report = { schema: 1, entry: key(entry), scope: { prefix, routes: routes && [...routes], maxRoutes },
    runtime: { channel, version: browser.version(), reducedMotion: "reduce", pixelRatio: 1 }, profiles, states: [], gaps: [], skips: [], blockedRequests: [] };
  const blocked = new Set();
  function recordBlocked(type, url) {
    const location = url.origin === entry.origin ? url.pathname : "outside origin";
    const value = type + " " + location;
    if (blocked.size < 80) blocked.add(value);
  }
  async function session(profile, work) {
    const context = await browser.newContext({ viewport: profile.viewport, hasTouch: profile.hasTouch,
      reducedMotion: "reduce", deviceScaleFactor: 1, serviceWorkers: "block", acceptDownloads: false, locale: "en-US" });
    try {
      await context.routeWebSocket("**/*", (socket) => { recordBlocked("websocket", new URL(socket.url())); socket.close(); });
      await context.route("**/*", async (route) => {
        const req = route.request();
        const url = new URL(req.url());
        const isDoc = req.resourceType() === "document";
        if (req.method() !== "GET" || !inScope(url) || (isDoc && !permittedDocument(url))) {
          recordBlocked(req.method() + " " + req.resourceType(), url);
          return route.abort("blockedbyclient");
        }
        // Inspect the first response so an HTTP redirect cannot leave the approved origin.
        try {
          const response = await route.fetch({ maxRedirects: 0, timeout: 6000 });
          try {
            if (response.status() >= 300 && response.status() < 400) {
              recordBlocked("redirect", url);
              return await route.abort("blockedbyclient");
            }
            await route.fulfill({ response });
          } finally { await response.dispose(); }
        } catch { await route.abort("failed").catch(() => {}); }
      });
      const page = await context.newPage();
      context.on("page", (other) => { if (other !== page) void other.close().catch(() => {}); });
      page.setDefaultTimeout(3000);
      page.setDefaultNavigationTimeout(7000);
      page.on("dialog", (dialog) => dialog.dismiss().catch(() => {}));
      const response = await page.goto(entry.href, { waitUntil: "load" });
      if (!response?.ok()) throw Error("The normal entry returned HTTP " + (response?.status() || "no response"));
      const failedDocuments = new Map();
      page.on("response", (res) => {
        if (res.request().resourceType() === "document" && !res.ok()) failedDocuments.set(res.url(), res.status());
      });
      await work(page, failedDocuments);
    } finally { await context.close(); }
  }

  async function capture(page, profile, id, steps, kind, failedDocuments) {
    if (!permittedPage(new URL(page.url()))) throw Error("Current page is outside the approved route list.");
    if (failedDocuments.has(page.url().split("#")[0])) throw Error("The document returned HTTP " + failedDocuments.get(page.url().split("#")[0]));
    await page.evaluate(() => document.fonts.ready);
    const surface = await page.evaluate(inspectSurface);
    const links = surface.links;
    delete surface.links;
    const screenshot = profile.name + "-" + id + ".png";
    await page.screenshot({ path: path.join(out, screenshot), animations: "disabled", timeout: 7000 });
    // ARIA snapshot preserves the browser-derived names alongside presentation groups.
    const accessibility = await page.locator("body").ariaSnapshot();
    report.states.push({ id, kind, profile: profile.name, route: key(page.url()), steps, screenshot, ...surface, accessibility });
    return links;
  }

  async function follow(page, target) {
    const link = page.locator("a[href]").nth(target.index);
    if (await link.evaluate((a) => a.href) !== target.href) throw Error("The rendered link changed during replay.");
    await link.click();
    await page.waitForURL(target.href, { waitUntil: "load" });
  }

  async function action(page, step, profile) {
    const target = step.selector && page.locator(step.selector);
    switch (step.do) {
      case "tab": return page.keyboard.press("Tab");
      case "key": return page.keyboard.press(step.key);
      case "fill": return target.fill(step.value);
      case "activate": return profile.hasTouch ? target.tap() : target.click();
      case "hover": if (profile.hasTouch) throw Error("Hover requires a pointer profile."); return target.hover();
      case "focusIs":
        if (!await target.evaluate((el) => document.activeElement === el)) throw Error("The keyboard focus did not reach " + step.selector);
        break;
    }
  }

  try {
    for (const profile of profiles) {
      const queue = [{ href: entry.href, chain: [] }];
      const discovered = new Set([entry.href]);
      for (const [index, target] of queue.entries()) {
        try {
          await session(profile, async (page, failedDocuments) => {
            for (const link of target.chain) await follow(page, link);
            const steps = target.chain.map((l) => ({ do: "follow", label: l.label, route: key(l.href) }));
            const links = await capture(page, profile, "route-" + (index + 1), steps, "route", failedDocuments);
            for (const link of links) {
              const url = new URL(link.href);
              if (discovered.has(url.href)) continue;
              const reason = !permittedPage(url) ? "outside declared scope" : link.download || link.newWindow ? "download or new window" : queue.length >= maxRoutes ? "route limit" : "";
              if (reason) {
                report.skips.push({ profile: profile.name, from: key(target.href), target: inScope(url) ? routeKey(url) : "outside scope", reason });
              } else {
                discovered.add(url.href);
                queue.push({ href: link.href, chain: [...target.chain, link] });
              }
            }
          });
        } catch (error) { report.gaps.push({ profile: profile.name, id: key(target.href), kind: "route", detail: error.message.split("\n")[0] }); }
      }
      for (const route of routes || []) {
        if (!report.states.some((s) => s.profile === profile.name && s.kind === "route" && s.route === route)
            && !report.gaps.some((g) => g.profile === profile.name && g.id === route)) {
          report.gaps.push({ profile: profile.name, kind: "route", id: route, detail: "No permitted visible link reached this declared route." });
        }
      }
      for (const recipe of recipes) {
        if (recipe.profiles && !recipe.profiles.includes(profile.name)) {
          report.skips.push({ profile: profile.name, target: recipe.id, reason: "outside recipe's input profiles" });
          continue;
        }
        let checkpoint = "entry";
        let lastView;
        try {
          await session(profile, async (page, failedDocuments) => {
            try {
              for (const [index, step] of recipe.steps.entries()) {
                checkpoint = "step " + (index + 1) + " (" + step.do + ")";
                await action(page, step, profile);
                if (!permittedPage(new URL(page.url()))) throw Error("Action left the declared scope.");
              }
              checkpoint = "expected observation";
              await page.waitForURL(resolve(recipe.expect.route).href, { waitUntil: "load", timeout: 3000 });
              const marker = page.locator(recipe.expect.selector);
              const observation = recipe.expect.text ? marker.filter({ hasText: recipe.expect.text }) : marker;
              await observation.waitFor({ state: "visible" });
              if (recipe.expect.hidden) await page.locator(recipe.expect.hidden).waitFor({ state: "hidden" });
              if (recipe.expect.focus) await action(page, { do: "focusIs", selector: recipe.expect.focus }, profile);
              await capture(page, profile, "state-" + recipe.id, recipe.steps, "interaction", failedDocuments);
            } catch (error) {
              if (permittedPage(new URL(page.url()))) {
                const screenshot = profile.name + "-gap-" + recipe.id + ".png";
                await page.screenshot({ path: path.join(out, screenshot), animations: "disabled", timeout: 3000 });
                lastView = { route: key(page.url()), screenshot };
              }
              throw error;
            }
          });
        } catch (error) {
          report.gaps.push({ profile: profile.name, id: recipe.id, kind: "interaction", checkpoint, expected: recipe.expect,
            steps: recipe.steps, lastView, detail: error.message.split("\n")[0], exploratory: recipe.exploratory === true });
        }
      }
    }
  } finally { await browser.close(); }
  report.blockedRequests = [...blocked];
  await fs.writeFile(path.join(out, "inventory.json"), JSON.stringify(report, null, 2) + "\n");
  const lines = ["# Rendered inventory", "", "Entry `" + report.entry + "`. Browser " + channel + " " + report.runtime.version + ".",
    "", "| View | State | Route | Evidence |", "| --- | --- | --- | --- |"];
  for (const s of report.states) lines.push(`| ${s.profile} | ${s.id} | \`${s.route}\` | [Screenshot](${s.screenshot}) |`);
  lines.push("", "## Coverage gaps", "");
  for (const g of report.gaps) lines.push(`- ${g.profile} · ${g.id} · ${g.checkpoint || g.kind} · ${g.detail}`);
  if (!report.gaps.length) lines.push("All declared observations were reached.");
  lines.push("", "See [inventory.json](inventory.json) for grouped components, computed styles, ARIA snapshots, action recipes, skipped links, blocked requests and prompts for visual review.");
  await fs.writeFile(path.join(out, "inventory.md"), lines.join("\n") + "\n");
  console.log(`${report.states.length} captures, ${report.gaps.length} gaps, ${report.skips.length} skipped links. See inventory.md and inventory.json.`);
  if (report.gaps.some((g) => !g.exploratory)) process.exitCode = 2;
}
main().catch((error) => { console.error(error.message); process.exitCode = 1; });
