"""Generate the 8 minimalist Obsidian-gallery static solution landing pages for RealRain.

Usage:
    python tools/build-solution-pages.py

Outputs:
  - crossroads/index.html, en/crossroads/index.html
  - merch-kodo/index.html, en/merch-kodo/index.html
  - kodo-market/index.html, en/kodo-market/index.html
  - daily/index.html, en/daily/index.html
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

GSC_CO_ID = "OOME1cFBIqfPWIe4tlzrmNE7grsRuY8s_axk7-4SNHc"
BING_ID = "29A28827F2D19CEDD50B5C5C47F5ED14"
OG_IMAGE = "https://realrain.co/assets/media/art/realrain-og.jpg?v=20261223-1"
CROSSROADS_OG_IMAGE = "https://realrain.co/assets/media/art/crossroads-og.jpg?v=20261230-2"

def load_crossroads_hero_svg() -> str:
    raw = (ROOT / "assets" / "logo" / "crossroads-symbol-reverse.svg").read_text(encoding="utf-8")
    raw = raw.replace("a4_2_", "cxdHero_")
    raw = raw.replace(' id="under-wings"', "").replace(' id="over-bridge"', "").replace(' id="galaxy-orbit-dots"', "")
    import re
    raw = re.sub(r"<\?xml[^>]*\?>\s*", "", raw)
    raw = re.sub(r"<title>[\s\S]*?</title>\s*", "", raw)
    raw = raw.replace(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 24" shape-rendering="geometricPrecision" role="img">',
        '<svg class="product-emblem product-emblem--crossroads" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 24" width="44" height="26" shape-rendering="geometricPrecision" aria-hidden="true" focusable="false">',
        1,
    )
    return raw.strip()

INLINE_CSS = """
:root{--bg:#050606;--surface:#0c0e0e;--border:rgba(244,243,239,.1);--border-hi:rgba(140,162,155,.38);--ink:#f4f3ef;--muted:#a1a09c;--subtle:#7e7e79;--accent:#8ca29b;--font-display:"Songti SC","Noto Serif SC",Georgia,serif;--font-sans:-apple-system,BlinkMacSystemFont,"PingFang SC","HarmonyOS Sans SC","Segoe UI",Roboto,sans-serif}
html[lang="en"]{--font-display:Georgia,"Times New Roman",serif}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--font-sans);font-size:15px;line-height:1.72;-webkit-font-smoothing:antialiased}
a{color:inherit}
.wrap{max-width:960px;margin:0 auto;padding:0 24px}
.top-nav{border-bottom:1px solid var(--border);position:sticky;top:0;background:rgba(5,6,6,.88);backdrop-filter:blur(12px);z-index:10}
.top-nav-inner{display:flex;align-items:center;justify-content:space-between;gap:16px;height:60px}
.brand{text-decoration:none;font-family:var(--font-display);font-size:18px;letter-spacing:.04em;display:inline-flex;align-items:center;gap:10px;white-space:nowrap}
.nav-links{display:flex;align-items:center;gap:16px;font-size:13px;color:var(--muted)}
.nav-links a{text-decoration:none;white-space:nowrap;transition:color .18s ease}
.nav-links a:hover,.nav-links a[aria-current="page"]{color:var(--ink)}
.lang-pill{border:1px solid var(--border);border-radius:999px;padding:3px 10px;font-size:12px}
.hero{padding:64px 0 40px;border-bottom:1px solid var(--border)}
.breadcrumb{display:flex;flex-wrap:wrap;gap:8px;font-size:12px;color:var(--subtle);margin:0 0 18px;list-style:none;padding:0}
.breadcrumb a{text-decoration:none}
.breadcrumb a:hover{color:var(--ink)}
.eyebrow-row{display:inline-flex;align-items:center;gap:12px;margin:0 0 14px}
.eyebrow-row .eyebrow{margin:0}
.product-emblem{display:block;flex-shrink:0}
.product-emblem--crossroads{width:44px;height:26px}
.eyebrow{margin:0 0 12px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
h1{margin:0 0 18px;font-family:var(--font-display);font-weight:500;font-size:clamp(30px,4.5vw,46px);line-height:1.18;letter-spacing:-.01em}
.lead{margin:0 0 28px;max-width:720px;color:var(--muted);font-size:16px;line-height:1.75}
.cta-row{display:flex;flex-wrap:wrap;align-items:center;gap:14px}
.btn{display:inline-flex;align-items:center;gap:8px;text-decoration:none;padding:11px 22px;border-radius:999px;font-size:14px;font-weight:500;transition:border-color .18s ease,background .18s ease}
.btn-primary{background:var(--ink);color:var(--bg)}
.btn-primary:hover{background:#e5e3dc}
.btn-ghost{border:1px solid var(--border);color:var(--ink)}
.btn-ghost:hover{border-color:var(--border-hi)}
.preview{margin:36px 0 0;border:1px solid var(--border);border-radius:14px;overflow:hidden;background:var(--surface)}
.preview img{display:block;width:100%;height:auto}
.sec{padding:44px 0;border-bottom:1px solid var(--border)}
.sec h2{margin:0 0 20px;font-family:var(--font-display);font-weight:500;font-size:24px;line-height:1.3}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.card{border:1px solid var(--border);border-radius:12px;padding:20px;background:var(--surface)}
.card h3{margin:0 0 8px;font-size:16px;font-weight:500;color:var(--ink)}
.card p{margin:0;font-size:14px;color:var(--muted)}
.faq{display:grid;gap:12px}
.faq details{border:1px solid var(--border);border-radius:12px;padding:16px 20px;background:var(--surface)}
.faq summary{cursor:pointer;font-weight:500;color:var(--ink);list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq p{margin:10px 0 0;font-size:14px;color:var(--muted)}
.cross{display:flex;flex-wrap:wrap;gap:12px;margin-top:12px}
.cross a{border:1px solid var(--border);border-radius:999px;padding:7px 14px;font-size:13px;color:var(--muted);text-decoration:none}
.cross a:hover{color:var(--ink);border-color:var(--border-hi)}
footer{padding:32px 0 48px;font-size:13px;color:var(--subtle);display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px}
footer a{text-decoration:none;color:var(--muted)}
footer a:hover{color:var(--ink)}
@media (max-width:640px){.wrap{padding:0 16px}.hero{padding:44px 0 32px}.top-nav-inner{gap:10px}.brand{font-size:15px}.nav-links{gap:8px;font-size:12px;overflow-x:auto;scrollbar-width:none}.nav-links::-webkit-scrollbar{display:none}.lang-pill{padding:2px 8px;font-size:11px}}
""".strip()

PAGES = [
    {
        "slug": "crossroads",
        "lang": "zh",
        "html_lang": "zh-Hans",
        "og_locale": "zh_CN",
        "title": "交汇之地 Crossroads｜AI 创意总监与多角色数字共创平台 - 非雨 RealRain",
        "description": "交汇之地 Crossroads 是非雨 RealRain 打造的 AI 创意总监与多角色数字共创平台，支持创作者与内容团队在统一设定约束下开展世界观构建、角色美术与视觉叙事协同。",
        "eyebrow": "Crossroads · 交汇之地",
        "h1": "AI 创意总监与多角色数字共创平台",
        "lead": "交汇之地（Crossroads）面向原创作者、企划与内容团队，提供由 AI 创意总监协同督导的数字共创工作流。在统一的角色与世界观约束下，多角色分工推进设定、分镜与视觉资产，让数字创意清晰演进。",
        "cta_label": "进入交汇之地 crossroads.realrain.co ↗",
        "cta_href": "https://crossroads.realrain.co/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=crossroads",
        "cta_subhost": "crossroads",
        "secondary_label": "了解造物工房 Merch Kodo",
        "secondary_href": "/merch-kodo/",
        "image": "/assets/media/editions/crossroads-ui.webp?v=20261230-2",
        "image_alt": "交汇之地 Crossroads AI 创意总监与多角色数字共创平台界面",
        "app_type": "WebApplication",
        "app_name": "交汇之地 Crossroads",
        "app_category": "DesignApplication",
        "app_os": "Web",
        "app_url": "https://crossroads.realrain.co/",
        "capabilities_heading": "核心共创能力",
        "capabilities": [
            ("AI 创意总监督导", "围绕世界观设定、美术风格与角色一致性提供结构化审校与迭代建议，降低多人协同中的走形与返工。"),
            ("多角色协同工作流", "支持编剧、画师、策划与监修在同一项目空间内并行推进分镜、立绘与衍生方案，版本脉络清晰可查。"),
            ("无缝衔接实体商品化", "在统一 RealRain 账户与授权契约下，成熟的数字设定与视觉资产可直接对接造物工房 Merch Kodo 推进实体周边开发。"),
        ],
        "faq_heading": "常见问题",
        "faqs": [
            ("交汇之地 Crossroads 的核心定位是什么？", "交汇之地是非雨 RealRain 四条核心产品主线中的独立 AI 创意总监与多角色数字共创平台，专注辅助原创作者与团队完成世界观设定、角色与视觉内容协同创作。"),
            ("交汇之地与造物市集 Kodo Market 有何区别？", "交汇之地聚焦上游数字内容与 AI 协同共创；实体周边打样与发行由造物工房 Merch Kodo 承接，消费者选购正版周边由造物市集 Kodo Market 承接。"),
            ("在交汇之地创作的设定能否进一步制作实体周边？", "可以。凭借统一的 RealRain 账户与清晰署名记录，创作者可将定稿视觉资产引入造物工房 Merch Kodo 完成打样、POD 生产并在造物市集发售。"),
        ],
    },
    {
        "slug": "crossroads",
        "lang": "en",
        "html_lang": "en",
        "og_locale": "en_US",
        "title": "Crossroads | AI Creative Director & Multi-Role Digital Co-Creation Platform - RealRain",
        "description": "Crossroads by RealRain is an AI Creative Director and multi-role digital co-creation platform for creators and teams building worlds, characters, and visual stories with clear attribution.",
        "eyebrow": "Crossroads · AI Co-Creation",
        "h1": "AI Creative Director & Multi-Role Digital Co-Creation",
        "lead": "Crossroads equips independent creators, storytellers, and creative teams with AI-supervised multi-role workflows. Keep character design, world lore, and visual direction coherent across collaborators from concept to production.",
        "cta_label": "Open Crossroads · crossroads.realrain.co ↗",
        "cta_href": "https://crossroads.realrain.co/?lang=en&utm_source=realrain_web&utm_medium=solution_page&utm_campaign=crossroads",
        "cta_subhost": "crossroads",
        "secondary_label": "Explore Merch Kodo",
        "secondary_href": "/en/merch-kodo/",
        "image": "/assets/media/editions/crossroads-ui.webp?v=20261230-2",
        "image_alt": "Crossroads AI Creative Director and multi-role digital co-creation workspace interface",
        "app_type": "WebApplication",
        "app_name": "Crossroads",
        "app_category": "DesignApplication",
        "app_os": "Web",
        "app_url": "https://crossroads.realrain.co/",
        "capabilities_heading": "Core Co-Creation Capabilities",
        "capabilities": [
            ("AI Creative Direction & Supervision", "Structured consistency checks and creative guidance across character sheets, visual tone, and world rules."),
            ("Multi-Role Collaborative Workflows", "Writers, illustrators, and directors iterate together on storyboards, visual assets, and derivative concepts with full version history."),
            ("Direct Path to Physical Editions", "Under one RealRain Account and clear attribution contract, finalized artwork transitions smoothly into Merch Kodo and Kodo Market."),
        ],
        "faq_heading": "Frequently Asked Questions",
        "faqs": [
            ("What is Crossroads built for?", "Crossroads is RealRain's AI Creative Director and digital co-creation platform for building cohesive worlds, characters, and visual stories across multiple collaborators."),
            ("How is Crossroads different from Kodo Market?", "Crossroads focuses on upstream digital creation and AI-supervised collaboration, Merch Kodo handles merchant sampling and multichannel publishing, and Kodo Market serves fans discovering physical editions."),
            ("Can artwork created in Crossroads be turned into physical merchandise?", "Yes. With unified RealRain Accounts and clear attribution, creators can bring approved assets directly into Merch Kodo for sampling, POD, and Kodo Market drops."),
        ],
    },
    {
        "slug": "merch-kodo",
        "lang": "zh",
        "html_lang": "zh-Hans",
        "og_locale": "zh_CN",
        "title": "造物工房 Merch Kodo｜商家 AI 周边造物、POD 按需生产与多渠道发行 - 非雨 RealRain",
        "description": "造物工房 Merch Kodo 是非雨 RealRain 面向 IP 方、社团与独立商家的 AI 周边造物与多渠道发行工作台，提供参数化刀版打样、零库存 POD 按需生产、品牌直营店与履约核算。",
        "eyebrow": "Merch Kodo · 造物工房",
        "h1": "商家 AI 周边造物与多渠道发行工作台",
        "lead": "造物工房（Merch Kodo）面向 IP 方、同人社团与独立周边商家，一站式打通素材整理、参数化刀版打样、零库存 POD 按需生产、品牌独立直营店与多渠道刊登履约。",
        "cta_label": "进入造物工房 kodo.realrain.co ↗",
        "cta_href": "https://kodo.realrain.co/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=merch-kodo",
        "cta_subhost": "kodo",
        "secondary_label": "了解造物市集 Kodo Market",
        "secondary_href": "/kodo-market/",
        "image": "/assets/media/editions/merch-kodo-ui.webp?v=20261223-1",
        "image_alt": "造物工房 Merch Kodo 商家周边打样、POD 按需生产与多渠道发行工作台界面",
        "app_type": "SoftwareApplication",
        "app_name": "造物工房 Merch Kodo",
        "app_category": "BusinessApplication",
        "app_os": "Web, Android",
        "app_url": "https://kodo.realrain.co/",
        "capabilities_heading": "商家核心能力",
        "capabilities": [
            ("AI 周边造物与印前工艺", "围绕马口铁徽章（吧唧）、亚克力立牌、卡片色纸与织物等高频二次元品类，提供标准化参数刀版与清晰工艺规格。"),
            ("零库存 POD 与柔性供应链", "按订单触发柔性供应链按需生产与发货，也可灵活切换小批量现货排产，避免高起订量与库存积压。"),
            ("品牌直营店与多渠道发行", "统一管理商品主档、SKU、价格库存与独立品牌店铺，一键同步至造物市集 Kodo Market 及外部销售渠道。"),
        ],
        "faq_heading": "常见问题",
        "faqs": [
            ("造物工房 Merch Kodo 主要面向哪些用户？", "主要服务 IP 版权方、原创作者、同人社团及独立周边品牌商家，帮助完成周边商品开发、生产履约与多渠道经营。"),
            ("是否支持无库存 POD 按需生产与小批量打样？", "支持。工作台直接对接柔性按需生产（POD）与多工艺供应链，可根据作品热度灵活选择按需生产或小批量现货发售。"),
            ("造物工房与造物市集 Kodo Market 有何分工？", "造物工房（kodo.realrain.co）是商家经营与发行工作台，造物市集（market.realrain.co）是面向消费者的自有市集渠道，商家可一键将商品发布到造物市集或自有品牌直营店。"),
        ],
    },
    {
        "slug": "merch-kodo",
        "lang": "en",
        "html_lang": "en",
        "og_locale": "en_US",
        "title": "Merch Kodo | AI Merch Studio, Zero-Inventory POD & Multichannel Publishing - RealRain",
        "description": "Merch Kodo by RealRain is the merchant workbench for IP holders, indie brands, and circles covering print-ready AI merch sampling, zero-inventory POD, branded storefronts, and multichannel publishing.",
        "eyebrow": "Merch Kodo · Merchant Studio",
        "h1": "AI Merch Studio & Multichannel Publishing Workbench",
        "lead": "Merch Kodo equips IP holders, indie brands, and creator circles with print-ready die-lines, zero-inventory POD fulfillment, branded direct storefronts, and unified multichannel catalog and order management.",
        "cta_label": "Open Merch Kodo · kodo.realrain.co ↗",
        "cta_href": "https://kodo.realrain.co/?lang=en&utm_source=realrain_web&utm_medium=solution_page&utm_campaign=merch-kodo",
        "cta_subhost": "kodo",
        "secondary_label": "Explore Kodo Market",
        "secondary_href": "/en/kodo-market/",
        "image": "/assets/media/editions/merch-kodo-ui.webp?v=20261223-1",
        "image_alt": "Merch Kodo AI merch studio, POD publishing, and multichannel management interface",
        "app_type": "SoftwareApplication",
        "app_name": "Merch Kodo",
        "app_category": "BusinessApplication",
        "app_os": "Web, Android",
        "app_url": "https://kodo.realrain.co/",
        "capabilities_heading": "Merchant Capabilities",
        "capabilities": [
            ("Print-Ready AI Merch Studio", "Standardized die-lines and craft specs for tinplate badges, acrylic standees, collector cards, prints, and apparel."),
            ("Zero-Inventory POD & Flexible Runs", "Flexible on-demand production triggered by real orders, alongside small-batch pre-orders without heavy upfront MOQs."),
            ("Direct Storefronts & Multichannel Sync", "Manage SKUs, pricing, inventory, branded storefronts, and fulfillment settlement across Kodo Market and external channels."),
        ],
        "faq_heading": "Frequently Asked Questions",
        "faqs": [
            ("Who is Merch Kodo built for?", "Merch Kodo is built for IP holders, independent artists, doujin circles, and physical merchandise brands managing design, production, and multichannel sales."),
            ("Does Merch Kodo support zero-inventory print on demand?", "Yes. Creators can publish POD drops with flexible production and fulfillment, avoiding high upfront MOQs and leftover inventory."),
            ("How do Merch Kodo and Kodo Market divide responsibilities?", "Merch Kodo (kodo.realrain.co) is the merchant workbench for product development and publishing, while Kodo Market (market.realrain.co) is the first-party consumer marketplace where fans shop."),
        ],
    },
    {
        "slug": "kodo-market",
        "lang": "zh",
        "html_lang": "zh-Hans",
        "og_locale": "zh_CN",
        "title": "造物市集 Kodo Market｜自有二次元消费市集、小程序与正版实体周边 - 非雨 RealRain",
        "description": "造物市集 Kodo Market 是非雨 RealRain 面向二次元爱好者的自有消费市集，覆盖网页端、微信小程序与 Android 客户端，聚合原创企划、独立品牌店铺与正版定制周边。",
        "eyebrow": "Kodo Market · 造物市集",
        "h1": "发现原创系列、独立店铺与正版实体周边",
        "lead": "造物市集（Kodo Market）是非雨面向消费者的自有周边市集与交易渠道，覆盖网页端（market.realrain.co）、微信小程序与 Android 客户端。以清晰透明的材质工艺与发货周期，把喜爱的角色与原创企划带入日常生活。",
        "cta_label": "逛造物市集 market.realrain.co ↗",
        "cta_href": "https://market.realrain.co/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=kodo-market",
        "cta_subhost": "market",
        "secondary_label": "商家入驻造物工房",
        "secondary_href": "/merch-kodo/",
        "image": "/assets/media/editions/kodo-market-ui.webp?v=20261223-1",
        "image_alt": "造物市集 Kodo Market 精选企划、独立店铺与实体周边发现界面",
        "app_type": "ShoppingApplication",
        "app_name": "造物市集 Kodo Market",
        "app_category": "ShoppingApplication",
        "app_os": "Web, WeChat Mini-Program, Android",
        "app_url": "https://market.realrain.co/",
        "capabilities_heading": "市集消费体验",
        "capabilities": [
            ("精选企划与作品发现", "按原创插画、漫画故事、角色企划与现货周边清晰浏览，沉浸式发现来自独立创作者与品牌的新作。"),
            ("独立店铺与工艺透明", "汇集经造物工房直连发布的品牌店铺，每件徽章、立牌与纸品均标注真实材质工艺与预计发货周期。"),
            ("跨端顺滑下单与履约", "网页端、微信小程序与消费端 Android 数据实时互通，在统一 RealRain 账户下管理购物袋、订单与售后。"),
        ],
        "faq_heading": "常见问题",
        "faqs": [
            ("造物市集 Kodo Market 的官方访问地址是什么？", "造物市集网页端入口为 market.realrain.co，并同步提供官方微信小程序与消费端 Android 客户端。"),
            ("造物市集上的周边是如何生产与发货的？", "市集商品直接对接造物工房 Merch Kodo 的正版授权与柔性供应链，支持按需生产（POD）与现货发货，全程订单状态可追踪。"),
            ("独立创作者或商家如何在造物市集开店上架？", "创作者与商家可通过造物工房（kodo.realrain.co）完成商品打样与店铺配置，一键发布商品至造物市集。"),
        ],
    },
    {
        "slug": "kodo-market",
        "lang": "en",
        "html_lang": "en",
        "og_locale": "en_US",
        "title": "Kodo Market | First-Party Anime Merch Marketplace & Indie Shops - RealRain",
        "description": "Kodo Market by RealRain is the first-party consumer marketplace across web, WeChat Mini-Program, and Android connecting fans with original series, indie shops, and authentic physical editions.",
        "eyebrow": "Kodo Market · Consumer Marketplace",
        "h1": "Discover Original Series, Indie Shops & Physical Editions",
        "lead": "Kodo Market is RealRain's first-party consumer marketplace across web (market.realrain.co), WeChat Mini-Program, and Android. Browse curated original series and indie creator shops with transparent materials, craft specs, and delivery timelines.",
        "cta_label": "Visit Kodo Market · market.realrain.co ↗",
        "cta_href": "https://market.realrain.co/?lang=en&utm_source=realrain_web&utm_medium=solution_page&utm_campaign=kodo-market",
        "cta_subhost": "market",
        "secondary_label": "Publish with Merch Kodo",
        "secondary_href": "/en/merch-kodo/",
        "image": "/assets/media/editions/kodo-market-ui.webp?v=20261223-1",
        "image_alt": "Kodo Market consumer marketplace discovery feed, indie shops, and physical merchandise interface",
        "app_type": "ShoppingApplication",
        "app_name": "Kodo Market",
        "app_category": "ShoppingApplication",
        "app_os": "Web, WeChat Mini-Program, Android",
        "app_url": "https://market.realrain.co/",
        "capabilities_heading": "Marketplace Experience",
        "capabilities": [
            ("Curated Series & Creator Discovery", "Explore original illustrations, comic worlds, character projects, and in-stock physical editions in a calm, content-first feed."),
            ("Verified Indie Shops & Clear Specs", "Every badge, acrylic standee, and print lists real materials, finishing craft, and clear fulfillment lead times."),
            ("Unified Web, Mini-Program & Android", "Seamless bag, checkout, order tracking, and after-sales support synced under one RealRain Account."),
        ],
        "faq_heading": "Frequently Asked Questions",
        "faqs": [
            ("What is the official web address for Kodo Market?", "Kodo Market is accessible on the web at market.realrain.co, alongside our official WeChat Mini-Program and consumer Android app."),
            ("How are editions on Kodo Market produced and fulfilled?", "Listings connect directly to Merch Kodo's authorized flexible supply chain, supporting both on-demand POD and small-batch stock with full order tracking."),
            ("How can creators or brands sell on Kodo Market?", "Creators and merchants prepare designs, SKUs, and storefronts in Merch Kodo (kodo.realrain.co) and publish directly to Kodo Market."),
        ],
    },
    {
        "slug": "daily",
        "lang": "zh",
        "html_lang": "zh-Hans",
        "og_locale": "zh_CN",
        "title": "ACG Daily｜二次元日刊、新番发售日历与可编程个人日报 - 非雨 RealRain",
        "description": "ACG Daily 是非雨 RealRain 推出的二次元日刊与发售日历入口：提供个人可编程每日资讯流、动画/漫画/游戏发售日历、线下漫展街区指南与智能助手。",
        "eyebrow": "ACG Daily · 二次元日刊与发售日历",
        "h1": "二次元日刊、发售日历与可编程个人日报",
        "lead": "ACG Daily 为二次元爱好者整合高频日常体验：按个人偏好编排每日动画、漫画与游戏动态，跟踪播出与发售日历、探索线下二次元街区，并在统一账户下自然衔接造物市集实体周边发现。",
        "cta_label": "打开 ACG Daily · daily.realrain.co ↗",
        "cta_href": "https://daily.realrain.co/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=daily",
        "cta_subhost": "daily",
        "secondary_label": "探索造物市集实体周边",
        "secondary_href": "/kodo-market/",
        "image": "/assets/media/editions/acg-daily-ui.webp?v=20261223-1",
        "image_alt": "ACG Daily 二次元日刊、发售日历与线下街区指南界面",
        "app_type": "WebApplication",
        "app_name": "ACG Daily",
        "app_category": "EntertainmentApplication",
        "app_os": "Web, Android",
        "app_url": "https://daily.realrain.co/",
        "capabilities_heading": "核心体验",
        "capabilities": [
            ("个人可编程每日资讯流", "自定义关注的作品、制作公司与话题维度，过滤噪音，每天获取贴合自己口味的 ACG 摘要。"),
            ("新番排期与发售日程日历", "一站式追踪当季动画更新、游戏与周边发售时间节点，不错过心仪作品的重要时刻。"),
            ("线下街区与智能助手", "结合城市线下二次元街区地图与对话式智能助手，快速查找感兴趣的作品背景与打卡路线。"),
        ],
        "faq_heading": "常见问题",
        "faqs": [
            ("ACG Daily 主要解决什么问题？", "帮助二次元爱好者在一个清爽的入口里集中查看每日动态、新番与游戏排期以及线下街区信息，减少跨平台零散刷帖的时间成本。"),
            ("ACG Daily 支持哪些平台？", "支持 Web 端（daily.realrain.co）与 Android 客户端，并与非雨 RealRain 统一账户体系互通。"),
            ("ACG Daily 与造物市集 Kodo Market 是什么关系？", "ACG Daily 负责高频内容发现与发售日历陪伴，造物市集 Kodo Market 负责正版实体周边与独立店铺消费，两者同属非雨 RealRain 四条平级核心产品主线。"),
        ],
    },
    {
        "slug": "daily",
        "lang": "en",
        "html_lang": "en",
        "og_locale": "en_US",
        "title": "ACG Daily | Anime Release Calendar, Programmable Fandom Feed & District Guide - RealRain",
        "description": "ACG Daily by RealRain brings together a programmable personal anime/manga/game daily digest, seasonal release calendar, offline district guide, and AI companion.",
        "eyebrow": "ACG Daily · Daily Digest & Calendar",
        "h1": "Anime Release Calendar & Programmable Personal ACG Daily",
        "lead": "ACG Daily is RealRain's everyday fandom companion: tune your personal anime, manga, and game briefing, track seasonal broadcast and release calendars, explore offline districts, and connect naturally with Kodo Market.",
        "cta_label": "Open ACG Daily · daily.realrain.co ↗",
        "cta_href": "https://daily.realrain.co/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=daily",
        "cta_subhost": "daily",
        "secondary_label": "Explore Kodo Market",
        "secondary_href": "/en/kodo-market/",
        "image": "/assets/media/editions/acg-daily-ui.webp?v=20261223-1",
        "image_alt": "ACG Daily programmable personal feed, release calendar, and district guide interface",
        "app_type": "WebApplication",
        "app_name": "ACG Daily",
        "app_category": "EntertainmentApplication",
        "app_os": "Web, Android",
        "app_url": "https://daily.realrain.co/",
        "capabilities_heading": "Key Features",
        "capabilities": [
            ("Programmable Daily Digest", "Customize your feed by titles, studios, and topics to get a calm, high-signal daily ACG briefing."),
            ("Seasonal Release Calendar", "Track broadcast schedules, game launches, and fandom milestones in one clean timeline."),
            ("Offline District Guide & Companion", "Explore curated offline anime districts and ask the built-in companion for quick context on titles you follow."),
        ],
        "faq_heading": "Frequently Asked Questions",
        "faqs": [
            ("What makes ACG Daily different from standard news aggregators?", "ACG Daily lets you program your own signal, combining a focused daily briefing, release calendar, and offline district guide in one minimalist workspace."),
            ("Which platforms does ACG Daily support?", "ACG Daily is available on the web (daily.realrain.co) and Android, unified under your RealRain Account."),
            ("How does ACG Daily connect to Kodo Market?", "ACG Daily powers everyday discovery and release tracking, while Kodo Market connects fans with independent creators and physical editions."),
        ],
    },
]


def render_page(cfg: dict) -> str:
    slug = cfg["slug"]
    is_en = cfg["lang"] == "en"
    path_rel = f"/en/{slug}/" if is_en else f"/{slug}/"
    canonical = f"https://realrain.co{path_rel}"
    alt_zh_co = f"https://realrain.co/{slug}/"
    alt_en_co = f"https://realrain.co/en/{slug}/"
    alt_zh_art = f"https://realrain.art/{slug}/"
    alt_en_art = f"https://realrain.art/en/{slug}/"
    home_href = "/en/" if is_en else "/"
    home_name = "RealRain" if is_en else "非雨 RealRain"
    lang_switch_href = f"/{slug}/" if is_en else f"/en/{slug}/"
    lang_switch_label = "中文" if is_en else "EN"
    lang_switch_code = "zh-Hans" if is_en else "en"

    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": home_name,
                        "item": f"https://realrain.co{home_href}",
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": cfg["app_name"],
                        "item": canonical,
                    },
                ],
            },
            {
                "@type": cfg["app_type"],
                "name": cfg["app_name"],
                "url": cfg["app_url"],
                "applicationCategory": cfg["app_category"],
                "operatingSystem": cfg["app_os"],
                "description": cfg["description"],
                "publisher": {"@type": "Organization", "@id": "https://realrain.co/#organization", "name": home_name},
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in cfg["faqs"]
                ],
            },
        ],
    }

    nav_items = [
        ("crossroads", "Crossroads" if is_en else "交汇之地"),
        ("merch-kodo", "Merch Kodo" if is_en else "造物工房"),
        ("kodo-market", "Kodo Market" if is_en else "造物市集"),
        ("daily", "ACG Daily"),
    ]
    nav_html = "\n        ".join(
        f'<a href="{("/en/" if is_en else "/")}{s}/"{" aria-current=\"page\"" if s == slug else ""}>{html.escape(label)}</a>'
        for s, label in nav_items
    )
    cards_html = "\n        ".join(
        f'<article class="card"><h3>{html.escape(title)}</h3><p>{html.escape(body)}</p></article>'
        for title, body in cfg["capabilities"]
    )
    faq_html = "\n        ".join(
        f"<details{' open' if idx == 0 else ''}><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>"
        for idx, (q, a) in enumerate(cfg["faqs"])
    )
    cross_heading = "Explore Other RealRain Products" if is_en else "探索非雨 RealRain 其他产品线"
    cross_links = "\n        ".join(
        f'<a href="{("/en/" if is_en else "/")}{s}/">{html.escape(label)}</a>'
        for s, label in nav_items
        if s != slug
    )
    cross_links += f'\n        <a href="{home_href}">{html.escape("Back to RealRain Home" if is_en else "返回非雨官网首页")}</a>'

    ld_json = json.dumps(graph, ensure_ascii=False, indent=2)
    e = html.escape
    is_crossroads = slug == "crossroads"
    og_image = CROSSROADS_OG_IMAGE if is_crossroads else OG_IMAGE
    favicon_href = "/assets/logo/crossroads-favicon-32.png?v=20261230-2" if is_crossroads else "/assets/logo/favicon-64.png?v=20261123-1"
    apple_icon_tag = '\n  <link rel="apple-touch-icon" sizes="180x180" href="/assets/logo/crossroads-apple-touch-icon.png?v=20261230-2" />' if is_crossroads else ""
    theme_override = ":root{--accent:#68eaff;--border-hi:rgba(104,234,255,.38)}" if is_crossroads else ""
    eyebrow_block = (
        f'<div class="eyebrow-row">{load_crossroads_hero_svg()}<p class="eyebrow">{e(cfg["eyebrow"])}</p></div>'
        if is_crossroads
        else f'<p class="eyebrow">{e(cfg["eyebrow"])}</p>'
    )

    return f"""<!doctype html>
<html lang="{cfg['html_lang']}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <title>{e(cfg['title'])}</title>
  <meta name="description" content="{e(cfg['description'])}" />
  <meta name="theme-color" content="#050606" />
  <meta name="google-site-verification" content="{GSC_CO_ID}" />
  <meta name="msvalidate.01" content="{BING_ID}" />
  <link rel="canonical" href="{canonical}" />
  <link rel="alternate" hreflang="zh-Hans" href="{alt_zh_co}" />
  <link rel="alternate" hreflang="en" href="{alt_en_co}" />
  <link rel="alternate" hreflang="zh-CN" href="{alt_zh_art}" />
  <link rel="alternate" hreflang="en-CN" href="{alt_en_art}" />
  <link rel="alternate" hreflang="x-default" href="{alt_zh_co}" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="{e(home_name)}" />
  <meta property="og:locale" content="{cfg['og_locale']}" />
  <meta property="og:title" content="{e(cfg['title'])}" />
  <meta property="og:description" content="{e(cfg['description'])}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="{og_image}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{e(cfg['title'])}" />
  <meta name="twitter:description" content="{e(cfg['description'])}" />
  <meta name="twitter:image" content="{og_image}" />
  <link rel="icon" type="image/png" href="{favicon_href}" />{apple_icon_tag}
  <script type="application/ld+json">
{ld_json}
  </script>
  <style>{INLINE_CSS}{theme_override}</style>
</head>
<body>
  <header class="top-nav">
    <div class="wrap top-nav-inner">
      <a class="brand" href="{home_href}">{e(home_name)}</a>
      <nav class="nav-links" aria-label="{e('Product lines' if is_en else '产品主线')}">
        {nav_html}
        <a class="lang-pill" href="{lang_switch_href}" hreflang="{lang_switch_code}" lang="{lang_switch_code}">{lang_switch_label}</a>
      </nav>
    </div>
  </header>

  <main class="wrap">
    <section class="hero">
      <ol class="breadcrumb">
        <li><a href="{home_href}">{e(home_name)}</a></li>
        <li aria-hidden="true">/</li>
        <li aria-current="page">{e(cfg['app_name'])}</li>
      </ol>
      {eyebrow_block}
      <h1>{e(cfg['h1'])}</h1>
      <p class="lead">{e(cfg['lead'])}</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="{e(cfg['cta_href'])}" data-product-cta="{e(cfg['cta_subhost'])}">{e(cfg['cta_label'])}</a>
        <a class="btn btn-ghost" href="{e(cfg['secondary_href'])}">{e(cfg['secondary_label'])}</a>
      </div>
      <figure class="preview">
        <img src="{e(cfg['image'])}" alt="{e(cfg['image_alt'])}" width="1120" height="669" loading="eager" decoding="async" />
      </figure>
    </section>

    <section class="sec">
      <h2>{e(cfg['capabilities_heading'])}</h2>
      <div class="grid">
        {cards_html}
      </div>
    </section>

    <section class="sec">
      <h2>{e(cfg['faq_heading'])}</h2>
      <div class="faq">
        {faq_html}
      </div>
    </section>

    <section class="sec">
      <h2>{e(cross_heading)}</h2>
      <div class="cross">
        {cross_links}
      </div>
    </section>
  </main>

  <footer class="wrap">
    <span>© 2026 RealRain · Hack to the Wonderland</span>
    <span><a href="mailto:contact@realrain.co">contact@realrain.co</a></span>
  </footer>

  <script>
    (function () {{
      var host = (location.hostname || "").toLowerCase();
      if (/(?:^|\.)realrain\.art$/.test(host)) {{
        var cta = document.querySelector("[data-product-cta]");
        if (cta) {{
          var href = cta.getAttribute("href") || "";
          cta.setAttribute("href", href.replace(/\.realrain\.co(?=\/|$)/, ".realrain.art"));
          cta.textContent = (cta.textContent || "").replace(/\.realrain\.co\b/g, ".realrain.art");
        }}
      }}
      var s = document.createElement("script");
      s.type = "module";
      s.src = "/site-analytics.js?v=20261223";
      s.async = true;
      document.head.appendChild(s);
    }})();
  </script>
</body>
</html>
"""


def main() -> None:
    for cfg in PAGES:
        out_dir = (ROOT / "en" / cfg["slug"]) if cfg["lang"] == "en" else (ROOT / cfg["slug"])
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / "index.html"
        content = render_page(cfg)
        out_file.write_text(content, encoding="utf-8", newline="\n")
        print(f"Generated {out_file.relative_to(ROOT)} ({len(content.encode('utf-8'))} B)")


if __name__ == "__main__":
    main()
