"""Generate the 6 minimalist Obsidian-gallery static solution landing pages for RealRain.

Usage:
    python tools/build-solution-pages.py

Outputs:
  - merch-kodo/index.html, en/merch-kodo/index.html
  - crossroads/index.html, en/crossroads/index.html
  - daily/index.html, en/daily/index.html
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

GSC_CO_ID = "OOME1cFBIqfPWIe4tlzrmNE7grsRuY8s_axk7-4SNHc"
BING_ID = "29A28827F2D19CEDD50B5C5C47F5ED14"
OG_IMAGE = "https://realrain.co/assets/media/art/realrain-og.jpg?v=20261119-13"

INLINE_CSS = """
:root{--bg:#050606;--surface:#0c0e0e;--border:rgba(244,243,239,.1);--border-hi:rgba(140,162,155,.38);--ink:#f4f3ef;--muted:#a1a09c;--subtle:#7e7e79;--accent:#8ca29b;--font-display:"Songti SC","Noto Serif SC",Georgia,serif;--font-sans:-apple-system,BlinkMacSystemFont,"PingFang SC","HarmonyOS Sans SC","Segoe UI",Roboto,sans-serif}
html[lang="en"]{--font-display:Georgia,"Times New Roman",serif}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--font-sans);font-size:15px;line-height:1.72;-webkit-font-smoothing:antialiased}
a{color:inherit}
.wrap{max-width:960px;margin:0 auto;padding:0 24px}
.top-nav{border-bottom:1px solid var(--border);position:sticky;top:0;background:rgba(5,6,6,.88);backdrop-filter:blur(12px);z-index:10}
.top-nav-inner{display:flex;align-items:center;justify-content:space-between;gap:16px;height:60px}
.brand{text-decoration:none;font-family:var(--font-display);font-size:18px;letter-spacing:.04em;display:inline-flex;align-items:center;gap:10px}
.nav-links{display:flex;align-items:center;gap:18px;font-size:13px;color:var(--muted)}
.nav-links a{text-decoration:none;transition:color .18s ease}
.nav-links a:hover,.nav-links a[aria-current="page"]{color:var(--ink)}
.lang-pill{border:1px solid var(--border);border-radius:999px;padding:3px 10px;font-size:12px}
.hero{padding:64px 0 40px;border-bottom:1px solid var(--border)}
.breadcrumb{display:flex;flex-wrap:wrap;gap:8px;font-size:12px;color:var(--subtle);margin:0 0 18px;list-style:none;padding:0}
.breadcrumb a{text-decoration:none}
.breadcrumb a:hover{color:var(--ink)}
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
@media (max-width:640px){.hero{padding:44px 0 32px}.nav-links{gap:12px;font-size:12px}}
""".strip()

PAGES = [
    {
        "slug": "merch-kodo",
        "lang": "zh",
        "html_lang": "zh-Hans",
        "og_locale": "zh_CN",
        "title": "造物工房 Merch Kodo｜二次元周边打样、POD 按需生产与独立店铺发行平台 - 非雨 RealRain",
        "description": "面向二次元 IP 方、同人社团与独立创作者的一站式周边开发与多渠道发行工作台：支持马口铁吧唧、亚克力立牌、色纸等谷子打样、零库存 POD 按需生产、独立品牌建店与履约核算。",
        "eyebrow": "Merch Kodo · 造物工房",
        "h1": "二次元周边开发、POD 按需生产与多渠道独立店铺",
        "lead": "造物工房（Merch Kodo / RainShop）面向 IP 方、原创品牌与同人主催，打通从角色素材整理、参数化刀版打样、零库存按需生产到独立品牌店铺与多渠道履约核算的完整周边经营链路。",
        "cta_label": "进入造物工房商家工作台 ↗",
        "cta_co": "https://kodo.realrain.co/rainfair/merchant/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=merch-kodo",
        "cta_art": "https://kodo.realrain.art/rainfair/merchant/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=merch-kodo",
        "secondary_label": "查看交汇之地消费者商城",
        "secondary_href": "/crossroads/",
        "image": "/assets/media/editions/merch-kodo-ui.webp?v=20261122-1",
        "image_alt": "造物工房 Merch Kodo 二次元周边打样、POD 按需生产与品牌店铺工作台界面",
        "app_type": "SoftwareApplication",
        "app_name": "造物工房 Merch Kodo",
        "app_category": "BusinessApplication",
        "app_os": "Web, Android",
        "app_url": "https://kodo.realrain.co/rainfair/merchant/",
        "capabilities_heading": "核心能力",
        "capabilities": [
            ("谷子打样与印前工艺", "围绕马口铁徽章（吧唧）、亚克力立牌、卡片色纸与织物等高频二次元品类，提供标准化参数刀版与清晰工艺规格。"),
            ("零库存 POD 按需生产", "按订单触发柔性供应链生产与发货，大幅降低同人社团与独立品牌的前期压货风险与起订量门槛。"),
            ("独立品牌建店与多渠道发行", "统一管理商品 SKU、店铺页面与发货履约，一键对接交汇之地 Web 与微信小程序等消费者渠道。"),
        ],
        "faq_heading": "常见问题",
        "faqs": [
            ("造物工房 Merch Kodo 适合哪些商家或创作者？", "适合二次元 IP 版权方、原创插画师、同人社团主催及独立周边品牌，用于快速完成谷子商品化开发、打样与线上发售。"),
            ("是否支持无库存 POD 按需生产与小批量打样？", "支持。工作台直接对接柔性按需生产（POD）与多工艺供应链，可根据作品热度灵活选择按需生产或小批量现货发售。"),
            ("上架后的商品会同步展示在哪些渠道？", "在造物工房配置并审核发布的商品，可同步展示在您的独立品牌店铺及交汇之地 Crossroads 网页与微信小程序中。"),
        ],
    },
    {
        "slug": "merch-kodo",
        "lang": "en",
        "html_lang": "en",
        "og_locale": "en_US",
        "title": "Merch Kodo | Anime Merch POD, Custom Sampling & Creator Storefront Platform - RealRain",
        "description": "End-to-end anime merchandise development and multichannel publishing studio for IP holders, indie brands, and creators: custom pin & standee sampling, zero-inventory POD fulfillment, and branded storefronts.",
        "eyebrow": "Merch Kodo · RainShop",
        "h1": "Anime Merch POD, Custom Sampling & Multichannel Storefronts",
        "lead": "Merch Kodo (RainShop) gives IP holders, indie labels, and fan circles one workspace to turn character artwork into print-ready merchandise, run zero-inventory print-on-demand fulfillment, and publish to branded storefronts.",
        "cta_label": "Open Merch Kodo Workspace ↗",
        "cta_co": "https://kodo.realrain.co/rainfair/merchant/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=merch-kodo",
        "cta_art": "https://kodo.realrain.art/rainfair/merchant/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=merch-kodo",
        "secondary_label": "Explore Crossroads Marketplace",
        "secondary_href": "/en/crossroads/",
        "image": "/assets/media/editions/merch-kodo-ui.webp?v=20261122-1",
        "image_alt": "Merch Kodo anime merch POD, product studio, and storefront publishing workspace",
        "app_type": "SoftwareApplication",
        "app_name": "Merch Kodo",
        "app_category": "BusinessApplication",
        "app_os": "Web, Android",
        "app_url": "https://kodo.realrain.co/rainfair/merchant/",
        "capabilities_heading": "Core Capabilities",
        "capabilities": [
            ("Print-Ready Merch Studio", "Standardized die-lines and craft specs for tinplate badges, acrylic standees, collector cards, prints, and apparel."),
            ("Zero-Inventory POD Fulfillment", "Flexible on-demand production triggered by real orders so creators and circles launch drops without warehouse risk."),
            ("Branded Storefronts & Multichannel Sync", "Manage SKUs, storefronts, and fulfillment settlement from one studio and publish seamlessly to Crossroads web and mini-program."),
        ],
        "faq_heading": "Frequently Asked Questions",
        "faqs": [
            ("Who is Merch Kodo built for?", "Anime IP holders, independent artists, doujin circles, and merchandise studios looking for a streamlined workflow from artwork to physical fulfillment."),
            ("Does Merch Kodo support zero-inventory print on demand?", "Yes. Creators can publish POD drops with flexible production and fulfillment, avoiding high upfront MOQs and leftover inventory."),
            ("Where do products published in Merch Kodo appear?", "Published items appear in your branded storefront and across the Crossroads web and WeChat Mini-Program discovery channels."),
        ],
    },
    {
        "slug": "crossroads",
        "lang": "zh",
        "html_lang": "zh-Hans",
        "og_locale": "zh_CN",
        "title": "交汇之地 Crossroads｜二次元创作者作品集、同人店铺与正版谷子商城 - 非雨 RealRain",
        "description": "交汇之地 Crossroads 是非雨 RealRain 面向二次元爱好者与创作者的消费与发现渠道：聚合独立创作者主页、入驻周边店铺与精选原创谷子，支持网页与微信小程序下单。",
        "eyebrow": "Crossroads · 交汇之地",
        "h1": "发现独立创作者、入驻店铺与精选二次元实体周边",
        "lead": "交汇之地（Crossroads）连接创作者主页、品牌独立店铺与实体谷子目录。爱好者可以在网页与微信小程序中浏览原创系列、查看每件周边的材质工艺与发货时效，并直接选购正版实体作品。",
        "cta_label": "进入交汇之地 Crossroads ↗",
        "cta_co": "https://crossroads.realrain.co/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=crossroads",
        "cta_art": "https://crossroads.realrain.art/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=crossroads",
        "secondary_label": "我是商家/主催，了解造物工房",
        "secondary_href": "/merch-kodo/",
        "image": "/assets/media/editions/crossroads-ui.webp?v=20261121-1",
        "image_alt": "交汇之地 Crossroads 精选作品系列、独立店铺与实体周边选购界面",
        "app_type": "WebApplication",
        "app_name": "交汇之地 Crossroads",
        "app_category": "ShoppingApplication",
        "app_os": "Web, WeChat Mini-Program, Android",
        "app_url": "https://crossroads.realrain.co/",
        "capabilities_heading": "你能在这里发现什么",
        "capabilities": [
            ("精选原创谷子与工艺透明", "覆盖马口铁吧唧、收藏卡片、立牌等多元实体周边，清晰展示材质、尺寸规格与预计发货周期。"),
            ("独立创作者与社团店铺矩阵", "按创作者主页、系列作品或入驻店铺自由浏览，直接支持喜爱的原创画师与独立品牌。"),
            ("网页与微信小程序无缝衔接", "支持支付宝、微信支付及完整履约追踪，随时随地收藏与回购限量及常驻周边。"),
        ],
        "faq_heading": "常见问题",
        "faqs": [
            ("交汇之地 Crossroads 上售卖的周边是正版授权或原创的吗？", "是的。入驻店铺由创作者、社团或品牌方通过造物工房 Merch Kodo 直接开设与上架，来源与署名清晰可溯。"),
            ("可以通过哪些终端访问和下单？", "您可以通过桌面/移动端浏览器访问 crossroads.realrain.art（海外访问 crossroads.realrain.co），或在微信小程序中直接浏览购买。"),
            ("创作者如何在交汇之地开店上架周边？", "注册统一的 RealRain 账户后进入造物工房 Merch Kodo，即可配置店铺、打样或接入按需生产并一键发布至交汇之地。"),
        ],
    },
    {
        "slug": "crossroads",
        "lang": "en",
        "html_lang": "en",
        "og_locale": "en_US",
        "title": "Crossroads | Indie Anime Creator Marketplace & Physical Merch Storefronts - RealRain",
        "description": "Discover independent anime creators, curated series, and branded merch storefronts on RealRain Crossroads. Transparent materials, craft specs, and physical editions across web and mini-program.",
        "eyebrow": "Crossroads · Consumer Channel",
        "h1": "Discover Indie Creators, Branded Shops & Physical Anime Merch",
        "lead": "Crossroads brings creator portfolios, curated art series, and branded merchandise storefronts together. Fans explore physical editions with transparent materials and fulfillment timelines across web and mini-program.",
        "cta_label": "Explore Crossroads ↗",
        "cta_co": "https://crossroads.realrain.co/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=crossroads",
        "cta_art": "https://crossroads.realrain.art/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=crossroads",
        "secondary_label": "Selling Merch? Explore Merch Kodo",
        "secondary_href": "/en/merch-kodo/",
        "image": "/assets/media/editions/crossroads-ui.webp?v=20261121-1",
        "image_alt": "Crossroads curated series, creator portfolios, and physical merch storefront interface",
        "app_type": "WebApplication",
        "app_name": "Crossroads",
        "app_category": "ShoppingApplication",
        "app_os": "Web, WeChat Mini-Program, Android",
        "app_url": "https://crossroads.realrain.co/",
        "capabilities_heading": "What You Can Explore",
        "capabilities": [
            ("Curated Physical Merch Catalog", "Browse tinplate badges, collector cards, acrylic standees, and seasonal drops with clear material and shipping specs."),
            ("Creator Portfolios & Indie Shops", "Follow creator profiles, art series, and independent storefronts directly backed by verified studios."),
            ("Web & Mini-Program Commerce", "Smooth browsing, checkout, and fulfillment tracking across desktop web, mobile web, and WeChat Mini-Program."),
        ],
        "faq_heading": "Frequently Asked Questions",
        "faqs": [
            ("Are items on Crossroads directly published by creators and brands?", "Yes. Storefronts are operated directly by creators, circles, and studios via Merch Kodo with clear attribution."),
            ("How can I browse Crossroads?", "Visit crossroads.realrain.co globally (or crossroads.realrain.art in mainland China) on desktop or mobile, or use the WeChat Mini-Program."),
            ("How do I open my own shop on Crossroads?", "Sign in with your RealRain Account in Merch Kodo to build your storefront, set up POD or stock SKUs, and publish straight to Crossroads."),
        ],
    },
    {
        "slug": "daily",
        "lang": "zh",
        "html_lang": "zh-Hans",
        "og_locale": "zh_CN",
        "title": "ACG Daily｜二次元新番排期、发售日历与个人可编程每日资讯 - 非雨 RealRain",
        "description": "ACG Daily 是非雨 RealRain 推出的二次元内容与日程陪伴入口：提供个人可编程每日资讯流、动画/漫画/游戏发售日历、线下漫展街区指南与智能助手。",
        "eyebrow": "ACG Daily · 每日资讯与日历",
        "h1": "二次元新番排期、发售日历与可编程个人日报",
        "lead": "ACG Daily 为二次元爱好者整合高频日常体验：按个人偏好编排每日动画、漫画与游戏动态，跟踪播出与发售日历、探索线下二次元街区，并在统一账户下自然衔接交汇之地周边发现。",
        "cta_label": "打开 ACG Daily ↗",
        "cta_co": "https://daily.realrain.co/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=daily",
        "cta_art": "https://daily.realrain.art/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=daily",
        "secondary_label": "探索交汇之地实体周边",
        "secondary_href": "/crossroads/",
        "image": "/assets/media/editions/acg-daily-ui.webp?v=20261121-1",
        "image_alt": "ACG Daily 可编程个人日报、发售日历与线下街区指南界面",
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
            ("ACG Daily 支持哪些平台？", "支持 Web 端与 Android 客户端，并与非雨 RealRain 统一账户体系互通。"),
            ("ACG Daily 与交汇之地 Crossroads 是什么关系？", "ACG Daily 负责高频内容发现与日常陪伴，交汇之地 Crossroads 负责实体周边与创作者店铺消费，两者同属非雨 RealRain 产品矩阵。"),
        ],
    },
    {
        "slug": "daily",
        "lang": "en",
        "html_lang": "en",
        "og_locale": "en_US",
        "title": "ACG Daily | Anime Release Calendar, Programmable Fandom Feed & District Guide - RealRain",
        "description": "ACG Daily by RealRain brings together a programmable personal anime/manga/game daily digest, seasonal release calendar, offline district guide, and AI companion.",
        "eyebrow": "ACG Daily · Programmable Media",
        "h1": "Anime Release Calendar & Programmable Personal ACG Daily",
        "lead": "ACG Daily is RealRain's everyday fandom companion: tune your personal anime, manga, and game briefing, track seasonal broadcast and release calendars, explore offline districts, and connect naturally with Crossroads.",
        "cta_label": "Open ACG Daily ↗",
        "cta_co": "https://daily.realrain.co/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=daily",
        "cta_art": "https://daily.realrain.art/?utm_source=realrain_web&utm_medium=solution_page&utm_campaign=daily",
        "secondary_label": "Explore Crossroads Merch",
        "secondary_href": "/en/crossroads/",
        "image": "/assets/media/editions/acg-daily-ui.webp?v=20261121-1",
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
            ("What makes ACG Daily different from standard news aggregators?", "ACG Daily lets you program your own signal—combining a focused daily briefing, release calendar, and offline district guide in one minimalist workspace."),
            ("Which platforms does ACG Daily support?", "ACG Daily is available on the web and Android, unified under your RealRain Account."),
            ("How does ACG Daily connect to Crossroads?", "ACG Daily powers everyday discovery and release tracking, while Crossroads connects fans with independent creators and physical editions."),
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
        ("merch-kodo", "Merch Kodo" if is_en else "造物工房"),
        ("crossroads", "Crossroads" if is_en else "交汇之地"),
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
  <meta property="og:image" content="{OG_IMAGE}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{e(cfg['title'])}" />
  <meta name="twitter:description" content="{e(cfg['description'])}" />
  <meta name="twitter:image" content="{OG_IMAGE}" />
  <link rel="icon" type="image/png" sizes="64x64" href="/assets/logo/favicon-64.png?v=20261123-1" />
  <script type="application/ld+json">
{ld_json}
  </script>
  <style>{INLINE_CSS}</style>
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
      <p class="eyebrow">{e(cfg['eyebrow'])}</p>
      <h1>{e(cfg['h1'])}</h1>
      <p class="lead">{e(cfg['lead'])}</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="{e(cfg['cta_co'])}" data-art-href="{e(cfg['cta_art'])}">{e(cfg['cta_label'])}</a>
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
      if (/(?:^|\\.)realrain\\.art$/i.test(window.location.hostname || "")) {{
        document.querySelectorAll("a[data-art-href]").forEach(function (el) {{
          var art = el.getAttribute("data-art-href");
          if (art) el.setAttribute("href", art);
        }});
      }}
      var s = document.createElement("script");
      s.src = "/site-analytics.js?v=20261202";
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
