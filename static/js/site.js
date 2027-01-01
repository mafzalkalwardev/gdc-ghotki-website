(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduce || typeof gsap === "undefined") {
    return;
  }

  var slips = document.querySelectorAll(".notice-slip");
  if (slips.length) {
    gsap.from(slips, {
      opacity: 0,
      y: 12,
      duration: 0.35,
      stagger: 0.08,
      ease: "power1.out",
    });
  }

  var rules = document.querySelectorAll("h2");
  if (rules.length && typeof ScrollTrigger !== "undefined") {
    gsap.registerPlugin(ScrollTrigger);
    rules.forEach(function (heading) {
      gsap.from(heading, {
        scrollTrigger: { trigger: heading, start: "top 90%" },
        borderBottomColor: "transparent",
        duration: 0.4,
      });
    });
  }
})();
