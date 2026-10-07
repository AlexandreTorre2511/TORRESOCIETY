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
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    });

    panel.addEventListener("click", function (event) {
      if (event.target.closest("a")) {
        panel.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
      }
    });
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
