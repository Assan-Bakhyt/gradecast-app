/* Light / dark theme.
   The theme is the data-theme attribute on the html element; style.css changes its colour
   variables. The new theme spreads as a circle from the theme button over the
   whole screen (View Transitions API). Only the theme choice is kept in the
   browser (localStorage); quiz answers are never stored. */
(function () {
  var root = document.documentElement;
  var KEY = "gf-theme";

  function current() {
    return root.getAttribute("data-theme") === "dark" ? "dark" : "light";
  }

  function updateButtons() {
    var dark = current() === "dark";
    document.querySelectorAll(".theme-toggle").forEach(function (btn) {
      var label = dark ? btn.dataset.toLight : btn.dataset.toDark;
      if (btn.getAttribute("aria-label") !== label) {
        btn.setAttribute("aria-label", label);
        btn.setAttribute("title", label);
      }
      btn.setAttribute("aria-pressed", dark ? "true" : "false");
    });
  }

  // First load: saved choice, otherwise the system setting
  if (!root.hasAttribute("data-theme")) {
    var saved = null;
    try { saved = localStorage.getItem(KEY); } catch (e) {}
    var systemDark = window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches;
    root.setAttribute("data-theme", saved || (systemDark ? "dark" : "light"));
  }
  updateButtons();

  if (window.__gfThemeReady) { return; }
  window.__gfThemeReady = true;

  // Integer custom property for the grade count-up in style.css
  // (written with \u003C escapes: a literal angle bracket could make the page sanitizer drop it)
  try {
    CSS.registerProperty({ name: "--num", syntax: "\u003Cinteger\u003E", inherits: false, initialValue: "0" });
  } catch (e) {}

  // Streamlit redraws the header: keep the button labels right
  var pending = false;
  new MutationObserver(function () {
    if (pending) { return; }
    pending = true;
    requestAnimationFrame(function () { pending = false; updateButtons(); });
  }).observe(document.body, { childList: true, subtree: true });

  document.addEventListener("click", function (event) {
    var btn = event.target.closest(".theme-toggle");
    if (!btn) { return; }
    var next = current() === "dark" ? "light" : "dark";

    function apply() {
      root.setAttribute("data-theme", next);
      try { localStorage.setItem(KEY, next); } catch (e) {}
      updateButtons();
    }

    var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!document.startViewTransition || reduce) { apply(); return; }

    // Circle from the centre of the button to the farthest corner of the window
    var box = btn.getBoundingClientRect();
    var x = box.left + box.width / 2;
    var y = box.top + box.height / 2;
    var radius = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));

    root.classList.add("theme-switching");
    btn.classList.add("spin");
    var transition = document.startViewTransition(apply);
    transition.ready.then(function () {
      root.animate(
        { clipPath: ["circle(0px at " + x + "px " + y + "px)",
                     "circle(" + radius + "px at " + x + "px " + y + "px)"] },
        { duration: 800, easing: "cubic-bezier(.7, 0, .25, 1)",
          pseudoElement: "::view-transition-new(root)" }
      );
    });
    transition.finished.finally(function () {
      root.classList.remove("theme-switching");
      btn.classList.remove("spin");
    });
  });

  // Language switch: the page content fades out at once, and fades in again when
  // the new texts have come from the server (the lang attribute of the page has
  // changed and the page has stopped changing for a short moment).
  // The header with the language buttons stays as it is.
  function waitForNewLanguage(oldLang) {
    return new Promise(function (resolve) {
      var main = document.querySelector('[data-testid="stMain"]') || document.body;
      var done = false;
      var quiet = null;
      var observer = new MutationObserver(function () {
        if (root.lang === oldLang) { return; }
        clearTimeout(quiet);
        quiet = setTimeout(finish, 120);
      });
      var limit = setTimeout(finish, 1500);   // never wait longer than this
      function finish() {
        if (done) { return; }
        done = true;
        observer.disconnect();
        clearTimeout(quiet);
        clearTimeout(limit);
        resolve();
      }
      observer.observe(main, { childList: true, subtree: true, characterData: true });
      observer.observe(root, { attributes: true, attributeFilter: ["lang"] });
    });
  }

  document.addEventListener("click", function (event) {
    var btn = event.target.closest(".st-key-lang_box button");
    // a click on the language that is already on changes nothing
    if (!btn || btn.getAttribute("aria-checked") === "true" || btn.dataset.selected === "true") { return; }
    var oldLang = root.lang;
    var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce) { return; }

    root.classList.add("lang-switching");
    waitForNewLanguage(oldLang).then(function () { root.classList.remove("lang-switching"); });
  }, true);
})();
