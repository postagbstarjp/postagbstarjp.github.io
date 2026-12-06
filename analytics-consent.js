(() => {
  "use strict";

  const settings = document.querySelector("#analytics-settings");
  const main = document.querySelector("main");
  if (!settings || !main || document.getElementById("analytics-consent-panel")) return;

  const storageKey = "site-analytics-consent-v1";
  const choiceLifetime = 180 * 24 * 60 * 60 * 1000;
  const measurementId = "G-9HD9PZ9S12";
  const disableKey = "ga-disable-" + measurementId;
  const tagUrl = "https://www.googletagmanager.com/gtm.js?id=GTM-MW7XZDNS";
  const isPublicSite = location.origin === "https://postagbstarjp.github.io";
  const deniedConsent = {
    analytics_storage: "denied",
    ad_storage: "denied",
    ad_user_data: "denied",
    ad_personalization: "denied",
  };

  let tagRequested = false;
  let stylesReady = false;
  let expiryTimer;
  let opener;

  const panel = document.createElement("aside");
  panel.id = "analytics-consent-panel";
  panel.className = "analytics-consent-banner";
  panel.setAttribute("aria-labelledby", "analytics-consent-title");
  panel.innerHTML = `
    <div class="analytics-consent-copy">
      <h2 id="analytics-consent-title" tabindex="-1">Google Analyticsによるアクセス解析</h2>
      <p>今後の研究紹介や情報発信の参考とするため、Google Analyticsによるアクセス解析にご協力いただければ幸いです。</p>
      <p class="analytics-consent-status" role="status"></p>
    </div>
    <div class="analytics-consent-actions">
      <div class="analytics-consent-choices">
        <button type="button" data-choice="granted">許可する</button>
        <button type="button" data-choice="denied">許可しない</button>
      </div>
      <a href="/privacy/#main">プライバシーポリシー</a>
      <button type="button" data-close hidden>閉じる</button>
    </div>`;
  panel.hidden = true;
  document.body.append(panel);

  const settingsButton = settings.querySelector("button");
  const heading = panel.querySelector("h2");
  const status = panel.querySelector(".analytics-consent-status");
  const closeButton = panel.querySelector("[data-close]");

  function updateScrollClearance() {
    const clearance = panel.hidden ? 0 : Math.ceil(window.innerHeight - panel.getBoundingClientRect().top) + 8;
    document.documentElement.style.setProperty("--analytics-clearance", clearance + "px");
  }

  new ResizeObserver(updateScrollClearance).observe(panel);
  window.addEventListener("resize", updateScrollClearance);
  document.addEventListener("focusin", event => {
    const target = event.target;
    if (panel.hidden || panel.contains(target) ||
        !target.matches("a, button, input, select, textarea, [tabindex]:not([tabindex='-1'])")) return;
    if (target.getBoundingClientRect().bottom > panel.getBoundingClientRect().top) {
      target.scrollIntoView({ block: "center", behavior: "instant" });
    }
  });

  function readChoice() {
    try {
      const raw = localStorage.getItem(storageKey);
      const saved = JSON.parse(raw);
      if ((saved?.choice === "granted" || saved?.choice === "denied") &&
          Number.isFinite(saved.expires)) {
        if (saved.expires > Date.now()) return saved;
        if (localStorage.getItem(storageKey) === raw) localStorage.removeItem(storageKey);
      }
    } catch {
      // A missing or unreadable choice leaves analytics disabled.
    }
    return null;
  }

  function startAnalytics() {
    if (!isPublicSite || tagRequested) return;
    tagRequested = true;
    window[disableKey] = false;
    window.dataLayer = window.dataLayer || [];
    function gtag() { window.dataLayer.push(arguments); }

    gtag("consent", "default", deniedConsent);
    gtag("consent", "update", { ...deniedConsent, analytics_storage: "granted" });
    gtag("set", {
      allow_google_signals: false,
      allow_ad_personalization_signals: false,
      cookie_path: "/",
    });
    gtag("js", new Date());

    const tag = document.createElement("script");
    tag.async = true;
    tag.src = tagUrl;
    document.head.append(tag);
  }

  function clearAnalyticsCookies() {
    const names = ["_ga", "_ga_" + measurementId.slice(2)];
    const visibleNames = document.cookie.split(/;\s*/).map(cookie => cookie.split("=")[0]);
    for (const name of names) {
      if (!visibleNames.includes(name)) continue;
      const expired = name + "=; Max-Age=0; Path=/";
      document.cookie = expired;
      document.cookie = expired + "; Domain=" + location.hostname;
    }
  }

  function reconcile() {
    if (!stylesReady) return;
    const saved = readChoice();
    clearTimeout(expiryTimer);
    if (saved) {
      expiryTimer = setTimeout(reconcile, Math.min(saved.expires - Date.now(), 2147483647));
    }

    if (saved?.choice === "granted") {
      startAnalytics();
    } else {
      window[disableKey] = true;
      if (isPublicSite) clearAnalyticsCookies();
      if (tagRequested) {
        // A new document ensures that the previously loaded runtime is gone.
        location.reload();
        return;
      }
    }

    panel.hidden = Boolean(saved) && !opener;
    closeButton.hidden = !saved;
    status.textContent = {
      granted: "現在の設定は「許可する」です。",
      denied: "現在の設定は「許可しない」です。",
    }[saved?.choice] || "";
    updateScrollClearance();
  }

  function closeSettings() {
    const previous = opener;
    opener = undefined;
    reconcile();
    if (previous) previous.focus();
  }

  settingsButton.addEventListener("click", () => {
    opener = settingsButton;
    reconcile();
    heading.focus();
  });
  closeButton.addEventListener("click", closeSettings);
  panel.addEventListener("keydown", event => {
    if (event.key === "Escape" && opener && readChoice()) closeSettings();
  });
  panel.addEventListener("click", event => {
    const choice = event.target.dataset.choice;
    if (!choice) return;
    try {
      localStorage.setItem(storageKey, JSON.stringify({ choice, expires: Date.now() + choiceLifetime }));
    } catch {
      if (choice === "granted") {
        status.textContent = "ブラウザーに選択を保存できないため、アクセス解析を開始できません。";
        return;
      }
      try {
        localStorage.removeItem(storageKey);
      } catch {
        // Storage may be unavailable. The next page will default to denial.
      }
    }
    const previous = opener;
    opener = undefined;
    reconcile();
    if (previous) {
      previous.focus();
    } else if (panel.hidden) {
      if (!main.hasAttribute("tabindex")) main.tabIndex = -1;
      main.focus({ preventScroll: true });
    } else {
      status.textContent = "アクセス解析は停止しています。ブラウザーに選択を保存できませんでした。";
    }
  });

  window.addEventListener("storage", event => {
    if (event.key === storageKey || event.key === null) reconcile();
  });
  window.addEventListener("pageshow", reconcile);

  // A stale or unavailable stylesheet must never expose an unstyled notice.
  const stylesheet = document.createElement("link");
  stylesheet.rel = "stylesheet";
  stylesheet.href = "/analytics-consent.css?v=20261206.2";
  stylesheet.addEventListener("load", () => {
    if (getComputedStyle(panel).position !== "fixed") return;
    stylesReady = true;
    settings.hidden = false;
    reconcile();
  }, { once: true });
  document.head.append(stylesheet);
})();
