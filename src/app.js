/* Language switching + mobile menu. No storage, no external calls. */
(function () {
  "use strict";

  const DEFAULT_LANG = "en";
  const htmlEl = document.documentElement;
  const menuButton = document.querySelector('[data-testid="menu"]');
  const navList = document.getElementById("nav-links");
  const langButtons = document.querySelectorAll(".lang-switch [data-lang]");

  function applyTranslations(lang) {
    const dict = I18N[lang];
    if (!dict) return;

    document.title = dict["page.title"];
    htmlEl.setAttribute("lang", dict["html.lang"] || lang);

    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const value = dict[el.getAttribute("data-i18n")];
      if (typeof value === "string") {
        el.textContent = value;
      }
    });

    document.querySelectorAll("[data-i18n-aria]").forEach((el) => {
      const value = dict[el.getAttribute("data-i18n-aria")];
      if (typeof value === "string") {
        el.setAttribute("aria-label", value);
      }
    });

    langButtons.forEach((btn) => {
      const active = btn.getAttribute("data-lang") === lang;
      btn.setAttribute("aria-pressed", active ? "true" : "false");
      btn.classList.toggle("active", active);
    });
  }

  let currentLang = DEFAULT_LANG;

  function setLang(lang) {
    currentLang = lang;
    applyTranslations(lang);
    syncMenuLabel();
  }

  function syncMenuLabel() {
    const dict = I18N[currentLang];
    const isOpen = menuButton.getAttribute("aria-expanded") === "true";
    menuButton.setAttribute("aria-label", isOpen ? dict["ui.closeMenu"] : dict["ui.menu"]);
  }

  function closeMenu() {
    menuButton.setAttribute("aria-expanded", "false");
    navList.hidden = true;
    syncMenuLabel();
  }

  function openMenu() {
    menuButton.setAttribute("aria-expanded", "true");
    navList.hidden = false;
    syncMenuLabel();
  }

  menuButton.addEventListener("click", function () {
    const isOpen = menuButton.getAttribute("aria-expanded") === "true";
    if (isOpen) {
      closeMenu();
    } else {
      openMenu();
    }
  });

  navList.addEventListener("click", function (event) {
    if (event.target.closest("a")) {
      closeMenu();
    }
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && menuButton.getAttribute("aria-expanded") === "true") {
      closeMenu();
      menuButton.focus();
    }
  });

  document.addEventListener("click", function (event) {
    if (menuButton.getAttribute("aria-expanded") !== "true") return;
    if (!event.target.closest(".site-nav")) {
      closeMenu();
    }
  });

  langButtons.forEach((btn) => {
    btn.addEventListener("click", function () {
      setLang(btn.getAttribute("data-lang"));
    });
  });

  window.addEventListener("scroll", function () {
    if (menuButton.getAttribute("aria-expanded") === "true") {
      closeMenu();
    }
  }, { passive: true });

  const NAV_QUERY = "(min-width: 1320px)";

  function syncNavToViewport() {
    if (window.matchMedia(NAV_QUERY).matches) {
      navList.hidden = false;
      menuButton.setAttribute("aria-expanded", "false");
    } else {
      closeMenu();
    }
    syncMenuLabel();
  }
  window.matchMedia(NAV_QUERY).addEventListener("change", syncNavToViewport);

  setLang(DEFAULT_LANG);
  syncNavToViewport();
})();
