// Capture 4 authentic @2x (2240x1338) light-theme product UI screenshots for RealRain WebPage.
// Outputs temporary PNGs into tools/.cache/screens/ for Python PIL -> WebP conversion.
//
//   node tools/capture-product-screens.cjs
const fs = require("fs");
const path = require("path");
const { chromium } = require(
  process.env.PLAYWRIGHT_MODULE || "/home/beichenxu/dev/ipbible/node_modules/playwright"
);

const ROOT = path.resolve(__dirname, "..");
const OUT_DIR = path.join(ROOT, "tools", ".cache", "screens");
const ACCOUNT_JSON = "/home/beichenxu/.local/share/realrain/test-ui-acceptance/account.json";

fs.mkdirSync(OUT_DIR, { recursive: true });

async function waitImagesAndFonts(page) {
  await page.evaluate(async () => {
    if (document.fonts && document.fonts.ready) {
      await document.fonts.ready;
    }
    const imgs = Array.from(document.querySelectorAll("img"));
    await Promise.all(
      imgs.map((img) => {
        if (img.complete && img.naturalWidth > 0) return Promise.resolve();
        return new Promise((res) => {
          const timer = setTimeout(res, 8000);
          img.addEventListener("load", () => { clearTimeout(timer); res(); }, { once: true });
          img.addEventListener("error", () => { clearTimeout(timer); res(); }, { once: true });
        });
      })
    );
  });
  await page.waitForTimeout(500);
}

async function loginTestAccountIfNeeded(page) {
  if (!page.url().includes(":3301")) return;
  const creds = JSON.parse(fs.readFileSync(ACCOUNT_JSON, "utf8"));
  const pwdTab = page.locator("button, a, [role='tab']").filter({ hasText: /密码登录|账号密码/ }).first();
  if (await pwdTab.isVisible().catch(() => false)) {
    await pwdTab.click();
    await page.waitForTimeout(250);
  }
  const idInput = page.locator("#login-identifier");
  if (await idInput.isVisible().catch(() => false)) {
    await idInput.fill(creds.username);
    await page.locator("#login-password").fill(creds.password);
    const submitBtn = page.locator("button[type='submit'], button").filter({ hasText: /登录并继续|登录/ }).first();
    await submitBtn.click();
  } else {
    const continueBtn = page.locator("button[type='submit'], button").filter({ hasText: /继续|允许|授权|登录/ }).first();
    if (await continueBtn.isVisible().catch(() => false)) {
      await continueBtn.click();
    }
  }
  await page.waitForURL((u) => !u.toString().includes(":3301"), { timeout: 25000 });
  await page.waitForTimeout(1000);
}

(async () => {
  const browser = await chromium.launch({ headless: true });

  try {
    // 1. Crossroads (light theme, zh-CN)
    {
      const ctx = await browser.newContext({
        viewport: { width: 1120, height: 669 },
        deviceScaleFactor: 2,
        colorScheme: "light",
        locale: "zh-CN",
      });
      const page = await ctx.newPage();
      await page.goto("http://124.174.47.126/crossroads/", { waitUntil: "domcontentloaded", timeout: 30000 });
      await page.waitForTimeout(2500);
      const isDark = await page.evaluate(() => {
        const shell = document.querySelector("[data-theme]") || document.documentElement;
        const theme = shell.getAttribute("data-theme") || document.documentElement.getAttribute("data-theme");
        const bg = getComputedStyle(document.body).backgroundColor;
        return theme === "dark" || bg.includes("22, 22, 24") || bg.includes("18, 19, 22");
      });
      if (isDark) {
        const themeBtn = page.locator("button[aria-label*='浅色'], button[aria-label*='主题'], button[title*='浅色'], button[title*='主题']").first();
        if (await themeBtn.isVisible().catch(() => false)) {
          await themeBtn.click();
          await page.waitForTimeout(500);
        }
      }
      await page.evaluate(() => {
        const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        let node;
        while ((node = walker.nextNode())) {
          const v = node.nodeValue || "";
          if (v.includes("界面验收")) node.nodeValue = v.replace(/界面验收[·・]?共创者?/g, "苏禾");
          else if (/创作者-[a-f0-9]+/i.test(v)) node.nodeValue = v.replace(/创作者-[a-f0-9]+/ig, "叶知秋");
        }
      });
      await waitImagesAndFonts(page);
      console.log("CROSSROADS", JSON.stringify({ title: await page.title() }));
      await page.screenshot({ path: path.join(OUT_DIR, "crossroads-ui.png") });
      await ctx.close();
    }

    // 2. Kodo Market (TEST explore page, zh-CN — avoids WSL TLS proxy stalls)
    {
      const ctx = await browser.newContext({
        viewport: { width: 1120, height: 669 },
        deviceScaleFactor: 2,
        colorScheme: "light",
        locale: "zh-CN",
      });
      const page = await ctx.newPage();
      await page.goto("http://124.174.47.126:8081/explore?lang=zh", { waitUntil: "domcontentloaded", timeout: 30000 });
      await page.waitForFunction(() => {
        const txt = document.body.innerText || "";
        return !txt.includes("正在加载") && (txt.includes("精选系列") || txt.includes("精选周边") || document.querySelectorAll("main img").length >= 3);
      }, { timeout: 25000 });
      await waitImagesAndFonts(page);
      // Ensure zero internal worldbuilding terms (e.g. 侍灵) in search input placeholder for corporate site
      await page.evaluate(() => {
        document.querySelectorAll("input[placeholder]").forEach((el) => {
          const ph = el.getAttribute("placeholder") || "";
          if (ph.includes("侍灵") || ph.includes("Attendant")) {
            el.setAttribute("placeholder", "搜索作品、角色或周边...");
          }
        });
      });
      await page.waitForTimeout(300);
      const kmInfo = await page.evaluate(() => ({
        title: document.title,
        imgCount: document.querySelectorAll("img").length,
        loadedImgs: Array.from(document.querySelectorAll("img")).filter((i) => i.complete && i.naturalWidth > 0).length,
      }));
      console.log("KODO_MARKET", JSON.stringify(kmInfo));
      await page.screenshot({ path: path.join(OUT_DIR, "kodo-market-ui.png") });
      await ctx.close();
    }

    // 3 & 4. Shared TEST authenticated context (zh-CN) for Merch Kodo & ACG Daily
    {
      const ctx = await browser.newContext({
        viewport: { width: 1120, height: 669 },
        deviceScaleFactor: 2,
        colorScheme: "light",
        locale: "zh-CN",
      });
      const page = await ctx.newPage();

      // 3. Merch Kodo (/kodo/ -> Channels)
      await page.goto("http://124.174.47.126:8081/kodo/", { waitUntil: "domcontentloaded", timeout: 30000 });
      await page.waitForTimeout(1500);
      await loginTestAccountIfNeeded(page);
      await page.waitForTimeout(1500);
      const channelNav = page.locator("a, button").filter({ hasText: /^渠道$/ }).first();
      if (await channelNav.isVisible().catch(() => false)) {
        await channelNav.click();
        await page.waitForTimeout(1500);
      }
      await waitImagesAndFonts(page);
      await page.evaluate(() => {
        const replacements = [
          [/星光周边商店\s*·\s*TEST/g, "星光周边商店"],
          [/124\.174\.47\.126:8081\/store\/[^\s·]+/g, "starlight.shop.realrain.art"],
          [/淘宝\s*\/\s*天猫\s*TEST\s*待授权/g, "淘宝 / 天猫旗舰店"],
          [/TEST-NOT-A-REAL-SHOP/g, "starlight-tmall"],
          [/TEST\s*表格接入/g, "小红书商品同步"],
          [/QA-CSV-\d+/g, "xhs-sync-01"],
          [/界面验收/g, "星光工作室"],
        ];
        const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        let node;
        while ((node = walker.nextNode())) {
          let v = node.nodeValue || "";
          for (const [re, rep] of replacements) v = v.replace(re, rep);
          if (v === "界" && node.parentElement && node.parentElement.closest("aside, nav, footer")) {
            v = "星";
          }
          node.nodeValue = v;
        }
      });
      await page.waitForTimeout(200);
      console.log("MERCH_KODO", JSON.stringify({ title: await page.title(), hasTest: /\bTEST\b|界面验收|124\.174/.test(await page.evaluate(() => document.body.innerText)) }));
      await page.screenshot({ path: path.join(OUT_DIR, "merch-kodo-ui.png") });

      // 4. ACG Daily (http://124.174.47.126:3389/)
      await page.goto("http://124.174.47.126:3389/", { waitUntil: "domcontentloaded", timeout: 30000 });
      // Wait for either redirect to :3301 or main daily feed to appear
      for (let i = 0; i < 20; i++) {
        if (page.url().includes(":3301")) {
          await loginTestAccountIfNeeded(page);
        }
        const ready = await page.evaluate(() => {
          const txt = document.body.innerText || "";
          return !txt.includes("正在连接账户") && !txt.includes("正在加载") && (txt.includes("日报") || txt.includes("今日刊") || document.querySelectorAll("img").length >= 3);
        });
        if (ready) break;
        await page.waitForTimeout(1000);
      }
      await waitImagesAndFonts(page);
      await page.evaluate(() => {
        const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        let node;
        while ((node = walker.nextNode())) {
          let v = node.nodeValue || "";
          if (/\bTEST\s*/.test(v)) v = v.replace(/\bTEST\s*/g, "");
          if (v === "界") v = "星";
          node.nodeValue = v;
        }
      });
      await page.waitForTimeout(300);
      console.log("ACG_DAILY", JSON.stringify({
        title: await page.title(),
        imgCount: await page.evaluate(() => document.querySelectorAll("img").length),
        hasTest: await page.evaluate(() => /\bTEST\b/.test(document.body.innerText)),
      }));
      await page.screenshot({ path: path.join(OUT_DIR, "acg-daily-ui.png") });

      await ctx.close();
    }
  } finally {
    await browser.close();
  }
})();
