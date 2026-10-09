/**
 * TORRE Society — progressive enhancement only.
 * Every page is fully readable and navigable with JavaScript disabled.
 */
(function () {
  "use strict";

  /* --- Sticky header state ---------------------------------------------- */
  var header = document.querySelector("[data-header]");

  if (header && !header.classList.contains("site-header--solid")) {
    var setHeaderState = function () {
      header.classList.toggle("is-scrolled", window.scrollY > 34);
    };
    setHeaderState();
    window.addEventListener("scroll", setHeaderState, { passive: true });
  }

  /* --- Mobile menu ------------------------------------------------------- */
  var toggle = document.querySelector("[data-menu-toggle]");
  var panel = document.querySelector("[data-menu-panel]");

  if (toggle && panel) {
    toggle.addEventListener("click", function () {
      var open = panel.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(open));
      // Labels come from the markup so the button speaks the page's language.
      toggle.setAttribute(
        "aria-label",
        open ? toggle.dataset.labelClose || "Close menu"
             : toggle.dataset.labelOpen || "Open menu"
      );
    });

    panel.addEventListener("click", function (event) {
      if (event.target.closest("a")) {
        panel.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  /* --- Hero video --------------------------------------------------------
     Deliberately conservative: nothing is requested until the page has
     finished loading, so the poster image remains the Largest Contentful
     Paint. Skipped when the visitor has asked for reduced motion, when the
     browser reports Save-Data, and over a 2G link. Phones play it too.      */
  var hero = document.querySelector("[data-hero-video]");

  if (hero) {
    var motionOk = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var conn = navigator.connection;
    var saveData = !!(conn && conn.saveData);

    // Mobile plays too, but only over a connection that can afford 2 MB.
    // effectiveType is unavailable on Safari, which reports nothing: in that
    // case we trust the viewport, where a phone on wifi is the common case.
    var slowLink = !!(conn && /^(slow-)?2g$/.test(conn.effectiveType || ""));

    if (motionOk && !saveData && !slowLink) {
      window.addEventListener("load", function () {
        var video = document.createElement("video");
        video.className = "hero__video";

        // muted and playsinline must be in place BEFORE the source is
        // attached: Safari decides whether a video may autoplay when it
        // starts selecting the resource, not when play() is called.
        video.muted = true;
        video.defaultMuted = true;
        video.playsInline = true;
        video.loop = true;
        video.preload = "auto";
        video.setAttribute("muted", "");
        video.setAttribute("playsinline", "");
        video.setAttribute("aria-hidden", "true");
        video.setAttribute("tabindex", "-1");

        video.src = hero.dataset.heroVideo;

        video.addEventListener("canplay", function () {
          var started = video.play();
          if (started && started.catch) {
            // Autoplay refused (power saving, browser policy): keep the still.
            started.then(function () { video.classList.add("is-ready"); })
                   .catch(function () { video.remove(); });
          } else {
            video.classList.add("is-ready");
          }
        }, { once: true });

        video.addEventListener("error", function () { video.remove(); }, { once: true });

        hero.appendChild(video);
      });
    }
  }

  /* --- Scroll reveal ----------------------------------------------------- */
  var reveals = document.querySelectorAll(".reveal");

  if (!reveals.length) return;

  if (!("IntersectionObserver" in window)) {
    reveals.forEach(function (el) { el.classList.add("is-visible"); });
    return;
  }

  var observer = new IntersectionObserver(function (entries, obs) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;
      entry.target.classList.add("is-visible");
      obs.unobserve(entry.target);
    });
  }, { threshold: 0.12, rootMargin: "0px 0px -40px" });

  reveals.forEach(function (el) { observer.observe(el); });
})();
