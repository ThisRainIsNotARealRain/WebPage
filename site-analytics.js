// One production-only collector shared across RealRain official sites and product surfaces.
// Keep GA enhanced page-history, form and site-search measurement disabled.
export const MEASUREMENT_ID = 'G-R9SRTGSJFG';
export const PRODUCTION_ORIGINS = new Set([
  'https://realrain.co',
  'https://realrain.art',
  'https://crossroads.realrain.art',
  'https://crossroads.realrain.co',
  'https://kodo.realrain.art',
  'https://kodo.realrain.co',
  'https://market.realrain.art',
  'https://market.realrain.co',
  'https://daily.realrain.art',
  'https://daily.realrain.co',
]);
const defaultProductionOrigin = 'https://realrain.art';
const installedKey = Symbol.for('realrain.site-analytics');
const pageTitles = {
  '/': '首页', '/en': '英文首页',
  '/merch-kodo': '造物工房方案', '/en/merch-kodo': 'Merch Kodo',
  '/kodo-market': '造物市集介绍', '/en/kodo-market': 'Kodo Market',
  '/crossroads': '交汇之地介绍', '/en/crossroads': 'Crossroads',
  '/daily': 'ACG Daily 介绍', '/en/daily': 'ACG Daily',
  '/explore': '发现', '/community/market': '市集',
  '/products': '周边选品', '/shops': '品牌店铺', '/store': '独立店铺', '/rainfair/merchant': '造物工房',
  '/activities': '活动', '/activities/welcome': '欢迎来到交汇之地',
  '/activities/detail': '活动详情',
  '/help': '帮助', '/terms': '用户协议', '/privacy': '隐私政策',
  '/profile': '创作者', '/series': '系列', '/works': '作品详情',
  '/goods': '商品详情', '/characters': '角色详情',
  '/login': '登录', '/auth': '身份验证', '/learn': '入门引导',
  '/camp': '营地', '/bag': '购物袋', '/orders': '订单',
  '/checkout': '结算', '/workroom': '工房', '/make': '周边设计',
  '/create': '发布作品', '/settings': '个人设置', '/messages': '消息',
  '/collection': '收藏', '/other': '其他页面',
};

function pageKind(pathname) {
  const path = pathname.replace(/\/+$/, '') || '/';
  if (Object.hasOwn(pageTitles, path)) return path;
  if (path === '/store' || path.startsWith('/store/')) return '/store';
  if (path.startsWith('/rainfair/merchant/')) return '/rainfair/merchant';
  if (path.startsWith('/shops/')) return '/shops';
  if (/^\/@[^/]+(?:\/[^/]+)?\/(?:manage|hall|review|imprint|archive)(?:\/|$)/.test(path)) return '/workroom';
  if (/^\/@[^/]+(?:\/[^/]+)?\/(works|goods|characters)\/[^/]+$/.test(path)) return '/' + path.split('/').at(-2);
  if (/^\/@[^/]+\/[^/]+$/.test(path)) return '/series';
  if (/^\/@[^/]+$/.test(path)) return '/profile';
  if (/^\/(?:art|content)\//.test(path)) return '/works';
  if (/^\/products\//.test(path)) return '/goods';
  if (/^\/characters\//.test(path)) return '/characters';
  if (/^\/activities\//.test(path)) return '/activities/detail';
  if (/^\/help\//.test(path)) return '/help';
  if (/^\/(?:auth|oauth|register|forgot-password|reset-password|verify-email)(?:\/|$)/.test(path)) return '/auth';
  if (/^\/(?:workroom|workspace|studio|ip|projects|cocreation|ontology-share|realms)(?:\/|$)/.test(path)) return '/workroom';
  if (/^\/(?:me|settings)(?:\/|$)/.test(path)) return '/settings';
  if (/^\/(?:messages|inbox)(?:\/|$)/.test(path)) return '/messages';
  if (/^\/(?:create|publish|creations|checks)(?:\/|$)/.test(path)) return '/create';
  for (const kind of ['camp', 'bag', 'orders', 'checkout', 'make', 'collection', 'login', 'learn']) {
    if (path.startsWith('/' + kind + '/')) return '/' + kind;
  }
  return '/other';
}

export function sanitizedUrl(value, baseOrigin = defaultProductionOrigin) {
  try {
    const url = new URL(value, baseOrigin);
    if (!['https:', 'http:'].includes(url.protocol)) return '';
    // Referrers outside RealRain public surfaces retain only the source origin, never their paths.
    return PRODUCTION_ORIGINS.has(url.origin) ? url.origin + pageKind(url.pathname) : url.origin + '/';
  } catch { return ''; }
}

function sanitizeSourceToken(raw) {
  const cleaned = String(raw || '').trim().toLowerCase();
  return /^[a-z0-9._-]{1,40}$/.test(cleaned) ? cleaned : '';
}

function deriveFirstTouchSource(target, currentOrigin) {
  try {
    const utm = sanitizeSourceToken(new URLSearchParams(target.location.search || '').get('utm_source'));
    if (utm) return utm;
  } catch {}
  try {
    if (target.document.referrer) {
      const refUrl = new URL(target.document.referrer, currentOrigin);
      if (['https:', 'http:'].includes(refUrl.protocol) && !PRODUCTION_ORIGINS.has(refUrl.origin)) {
        return refUrl.hostname.toLowerCase();
      }
    }
  } catch {}
  return 'direct';
}

export function installAnalytics(target, measurementId = MEASUREMENT_ID) {
  const currentOrigin = target?.location?.origin;
  if (!target || !PRODUCTION_ORIGINS.has(currentOrigin) || !/^G-[A-Z0-9]+$/.test(measurementId)) return;
  if (target.top && target.top !== target) return;
  if (target[installedKey]) return target[installedKey];
  const consentKey = 'realrain:analytics-consent:v1';
  const firstTouchKey = 'realrain:first-touch:v1';
  const disableKey = 'ga-disable-' + measurementId;
  let initialized = false, lastPath;
  let previousPage = target.document.referrer ? sanitizedUrl(target.document.referrer, currentOrigin) : '';
  const allowed = () => {try {return target.localStorage.getItem(consentKey) === 'granted';} catch {return false;}};
  function readFirstTouch(kind) {
    try {
      const stored = target.localStorage.getItem(firstTouchKey);
      if (stored) {
        const parsed = JSON.parse(stored);
        if (parsed && typeof parsed.source === 'string' && typeof parsed.landing === 'string') {
          return {first_touch_source: parsed.source, first_touch_landing: parsed.landing};
        }
      }
    } catch {}
    const record = {source: deriveFirstTouchSource(target, currentOrigin), landing: currentOrigin + kind};
    try {target.localStorage.setItem(firstTouchKey, JSON.stringify(record));} catch {}
    return {first_touch_source: record.source, first_touch_landing: record.landing};
  }
  function context() {
    const kind = pageKind(target.location.pathname);
    return {page_location: currentOrigin + kind, page_referrer: previousPage, page_title: pageTitles[kind] + ' · RealRain'};
  }
  function gtag() {target.dataLayer.push(arguments);}
  function track() {
    if (!initialized || !allowed() || target[disableKey]) return;
    const path = target.location.pathname;
    if (path === lastPath) return;
    const kind = pageKind(path);
    const page = context();
    const firstTouch = readFirstTouch(kind);
    gtag('set', page);
    gtag('config', measurementId, {send_page_view: false, allow_google_signals: false, allow_ad_personalization_signals: false, ...page});
    gtag('event', 'page_view', {...page, ...firstTouch, send_to: measurementId});
    previousPage = page.page_location;
    lastPath = path;
  }
  function syncConsent() {
    const enabled = allowed();
    target[disableKey] = !enabled;
    if (!enabled) {
      if (initialized) gtag('consent', 'update', {analytics_storage: 'denied'});
      try {target.localStorage.removeItem?.(firstTouchKey);} catch {}
      for (const cookie of (target.document.cookie || '').split(';')) {
        const name = cookie.split('=')[0].trim();
        if (/^_ga(?:_|$)/.test(name)) {
          for (const domain of ['', ';domain=realrain.art', ';domain=.realrain.art', ';domain=realrain.co', ';domain=.realrain.co']) {
            target.document.cookie = name + '=;max-age=0;path=/' + domain;
          }
        }
      }
      lastPath = undefined;
      previousPage = '';
      return;
    }
    if (!initialized) {
      target.dataLayer = target.dataLayer || [];
      target.gtag = gtag;
      gtag('consent', 'default', {analytics_storage: 'granted', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied'});
      gtag('set', {allow_google_signals: false, allow_ad_personalization_signals: false, ads_data_redaction: true, url_passthrough: false, ...context()});
      gtag('js', new Date());
      initialized = true;
      const script = target.document.createElement('script');
      script.async = true;
      script.referrerPolicy = 'origin';
      script.src = 'https://www.googletagmanager.com/gtag/js?id=' + measurementId;
      target.document.head.appendChild(script);
    } else gtag('consent', 'update', {analytics_storage: 'granted'});
    track();
  }
  target[installedKey] = {track};
  for (const method of ['pushState', 'replaceState']) {
    const original = target.history[method];
    target.history[method] = function (...args) {
      const result = original.apply(this, args);
      track();
      return result;
    };
  }
  target.addEventListener('popstate', track);
  target.addEventListener('realrain:analytics-consent', syncConsent);
  target.addEventListener('storage', event => {if (!event.key || event.key === consentKey) syncConsent();});
  syncConsent();
  return target[installedKey];
}

if (typeof window !== 'undefined') installAnalytics(window);
