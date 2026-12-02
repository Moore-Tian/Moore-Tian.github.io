const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];

/* dual avatar flip */
const portrait = $(".portrait");
if (portrait) {
  portrait.addEventListener("click", () => {
    const flipped = portrait.classList.toggle("is-flipped");
    portrait.setAttribute("aria-pressed", String(flipped));
    portrait.setAttribute("aria-label", flipped ? "Show illustrated avatar of Muzhao Tian" : "Show photo of Muzhao Tian");
    $(".portrait__face--front", portrait).setAttribute("aria-hidden", String(flipped));
    $(".portrait__face--back", portrait).setAttribute("aria-hidden", String(!flipped));
  });
}

/* nav: scrolled state + active section + back-to-top */
const nav = $(".nav");
const toTop = $(".to-top");
const links = $$(".nav__link");
const sections = links.map((a) => $(a.getAttribute("href"))).filter(Boolean);
const onScroll = () => {
  const y = window.scrollY;
  nav.classList.toggle("is-scrolled", y > 8);
  toTop.classList.toggle("is-visible", y > 600);
  let current = sections[0];
  for (const s of sections) if (s.getBoundingClientRect().top < 120) current = s;
  links.forEach((a) => a.classList.toggle("is-active", current && a.getAttribute("href") === "#" + current.id && y > 200));
};
window.addEventListener("scroll", onScroll, { passive: true });
onScroll();
toTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));

/* wechat copy */
const copyBtn = $("#wechat-copy");
if (copyBtn) {
  copyBtn.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText($("#wechat-id").textContent.trim());
      copyBtn.textContent = "Copied!";
    } catch {
      copyBtn.textContent = "Copy failed";
    }
    setTimeout(() => (copyBtn.textContent = "Copy"), 1600);
  });
}

/* reveal on scroll */
const io = new IntersectionObserver(
  (entries) => entries.forEach((e) => e.isIntersecting && (e.target.classList.add("is-in"), io.unobserve(e.target))),
  { rootMargin: "0px 0px -8% 0px" }
);
$$(".reveal").forEach((el) => io.observe(el));

/* footer year */
$("#year").textContent = new Date().getFullYear();

/* load the visitor map only when it is near the viewport */
(() => {
  const loader = document.querySelector('script[type="application/x-lazy-script"][data-src]');
  if (!loader) return;
  const load = () => { const s = document.createElement("script"); s.src = loader.dataset.src; s.async = true; loader.replaceWith(s); };
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { io.disconnect(); load(); } }, { rootMargin: "240px" });
    io.observe(loader.parentElement);
  } else window.addEventListener("load", load, { once: true });
})();
