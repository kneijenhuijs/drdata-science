// Maakt de OG-afbeeldingen en de screenshots voor de PR.
// Gebruik: start `python3 -m http.server 8765` in de repo-root en draai dan
// `node tools/render.cjs` (met `playwright` resolvebaar, bv. via NODE_PATH).
const { chromium } = require("playwright");
const path = require("path");

const BASE = process.env.BASE_URL || "http://localhost:8765";
const ROOT = path.resolve(__dirname, "..");

const ogPages = ["home", "advertentietest", "bureaus", "klantenzoeker", "msp"];
const pages = [
  ["home", "/"],
  ["advertentietest", "/advertentietest/"],
  ["bureaus", "/bureaus/"],
  ["klantenzoeker", "/klantenzoeker/"],
  ["msp", "/msp/"],
  ["privacy", "/privacy/"],
  ["bedankt", "/bedankt/?p=advertentietest"],
  ["404", "/404.html"],
];
const viewports = [
  ["desktop", { width: 1440, height: 900 }],
  ["mobiel", { width: 390, height: 844 }],
];

(async () => {
  const browser = await chromium.launch(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {});

  const og = await browser.newPage({ viewport: { width: 1200, height: 630 } });
  for (const name of ogPages) {
    await og.goto(`${BASE}/tools/og.html?p=${name}`);
    await og.screenshot({ path: path.join(ROOT, "assets/og", `${name}.png`) });
  }
  await og.close();

  for (const [vpName, viewport] of viewports) {
    const context = await browser.newContext({ viewport });
    const page = await context.newPage();
    for (const [name, url] of pages) {
      await page.goto(`${BASE}${url}`, { waitUntil: "networkidle" });
      await page.evaluate(() => document.querySelectorAll("details").forEach((d) => (d.open = true)));
      await page.screenshot({ path: path.join(ROOT, "docs/screenshots", `${name}-${vpName}.png`), fullPage: true });
    }
    await context.close();
  }

  await browser.close();
})();
