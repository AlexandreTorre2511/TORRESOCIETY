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

        // Order and autoplay both matter, and both matter only on iOS.
        //
        // Safari decides whether a video may start on its own when it begins
        // selecting the resource, so muted and playsinline have to be set
        // before the source. And iOS does not buffer a video at all until the
        // element is marked autoplay: it treats preload="auto" as metadata.
        // Waiting for canplay before calling play() therefore deadlocks
        // there — that event needs buffering that never starts, so play() is
        // never reached and the poster stays for ever.
        video.muted = true;
        video.defaultMuted = true;
        video.playsInline = true;
        video.autoplay = true;
        video.loop = true;
        video.preload = "auto";
        video.setAttribute("muted", "");
        video.setAttribute("playsinline", "");
        video.setAttribute("autoplay", "");
        video.setAttribute("aria-hidden", "true");
        video.setAttribute("tabindex", "-1");

        // Fade in only once frames are actually moving, never on a promise.
        var reveal = function () { video.classList.add("is-ready"); };
        video.addEventListener("playing", reveal, { once: true });
        video.addEventListener("timeupdate", function () {
          if (video.currentTime > 0) reveal();
        }, { once: true });

        // Only a real media failure removes the element. A refused play() is
        // not one: Chrome pauses video-only media in a background tab, and
        // iOS refuses it in low power mode. Both can change a second later,
        // so the element stays, invisible, and tries again when the page
        // becomes visible. Until it succeeds the poster is what shows.
        video.addEventListener("error", function () { video.remove(); }, { once: true });

        var attempt = function () {
          var started = video.play();
          if (started && started.catch) started.catch(function () {});
        };

        document.addEventListener("visibilitychange", function () {
          if (!document.hidden && video.paused) attempt();
        });

        hero.appendChild(video);
        video.src = hero.dataset.heroVideo;
        attempt();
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
