/* Editorial Portfolio Interactions — Riya Thasli K */

document.addEventListener("DOMContentLoaded", () => {
  initMasthead();
  initReveal();
  initHeroBackdrops();
  initWorkFilter();
  initLightbox();
  initCopy();
  initContactForm();
});

function showToast(msg) {
  const el = document.getElementById("toast");
  if (!el) return;
  el.textContent = msg;
  el.classList.add("is-show");
  clearTimeout(showToast._t);
  showToast._t = setTimeout(() => el.classList.remove("is-show"), 2600);
}

function initMasthead() {
  const header = document.getElementById("masthead");
  const toggle = document.getElementById("navToggle");
  const nav = document.getElementById("navMenu");
  if (header) {
    const sync = () => header.classList.toggle("is-scrolled", window.scrollY > 20);
    sync();
    window.addEventListener("scroll", sync, { passive: true });
  }
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(open));
    });
    nav.querySelectorAll("a").forEach((a) =>
      a.addEventListener("click", () => {
        nav.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
      })
    );
  }
}

function initReveal() {
  const items = Array.from(document.querySelectorAll(".reveal"));
  if (!items.length || !("IntersectionObserver" in window)) {
    items.forEach((el) => el.classList.add("is-visible"));
    return;
  }
  const revealAboveFold = () => {
    items.forEach((el) => {
      if (el.getBoundingClientRect().top <= window.innerHeight * 1.15) {
        el.classList.add("is-visible");
      }
    });
  };
  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.05 }
  );
  items.forEach((el) => io.observe(el));
  revealAboveFold();
  window.addEventListener("scroll", revealAboveFold, { passive: true });
}

function initHeroBackdrops() {
  const layers = Array.from(document.querySelectorAll(".hero-bg-layer"));
  const dots = Array.from(document.querySelectorAll(".bd-dot"));
  if (!layers.length) return;

  let idx = 0;
  let timer = null;

  const setActive = (next) => {
    idx = (next + layers.length) % layers.length;
    layers.forEach((layer, i) => layer.classList.toggle("is-active", i === idx));
    dots.forEach((dot, i) => dot.classList.toggle("is-active", i === idx));
  };

  const restart = () => {
    clearInterval(timer);
    timer = setInterval(() => setActive(idx + 1), 6500);
  };

  dots.forEach((d) => {
    d.addEventListener("click", () => {
      setActive(Number(d.dataset.bg || 0));
      restart();
    });
  });

  restart();
}

function initWorkFilter() {
  const pills = document.querySelectorAll(".filter-pills .pill");
  const cards = document.querySelectorAll("#workGrid .work-card");
  if (!pills.length || !cards.length) return;

  pills.forEach((pill) => {
    pill.addEventListener("click", () => {
      const f = pill.dataset.filter;
      pills.forEach((p) => p.classList.toggle("is-active", p === pill));
      cards.forEach((c) => {
        const show = f === "all" || c.dataset.category === f;
        c.classList.toggle("is-hidden", !show);
      });
    });
  });
}

function initLightbox() {
  const items = Array.from(document.querySelectorAll(".gal-item"));
  const box = document.getElementById("lightbox");
  if (!items.length || !box) return;

  const img = document.getElementById("lbImg");
  const meta = document.getElementById("lbMeta");
  const title = document.getElementById("lbTitle");
  const cap = document.getElementById("lbCaption");
  const closeBtn = document.getElementById("lbClose");
  const prevBtn = document.getElementById("lbPrev");
  const nextBtn = document.getElementById("lbNext");
  let idx = 0;

  const show = (i) => {
    idx = (i + items.length) % items.length;
    const el = items[idx];
    img.src = el.dataset.src;
    img.alt = el.dataset.title;
    meta.textContent = el.dataset.meta || "";
    title.textContent = el.dataset.title || "";
    cap.textContent = el.dataset.caption || "";
    box.classList.add("is-open");
    box.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
  };
  const hide = () => {
    box.classList.remove("is-open");
    box.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
  };

  items.forEach((el, i) => el.addEventListener("click", () => show(i)));
  closeBtn.addEventListener("click", hide);
  prevBtn.addEventListener("click", () => show(idx - 1));
  nextBtn.addEventListener("click", () => show(idx + 1));
  box.addEventListener("click", (e) => { if (e.target === box) hide(); });

  document.addEventListener("keydown", (e) => {
    if (!box.classList.contains("is-open")) return;
    if (e.key === "Escape") hide();
    if (e.key === "ArrowLeft") show(idx - 1);
    if (e.key === "ArrowRight") show(idx + 1);
  });
}

function initCopy() {
  document.querySelectorAll(".copy-mini").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const val = btn.dataset.copy;
      try { await navigator.clipboard.writeText(val); } catch {}
      showToast(`Copied: ${val}`);
    });
  });
}

function initContactForm() {
  const form = document.getElementById("contactForm");
  const fb = document.getElementById("formFeedback");
  const submit = document.getElementById("contactSubmit");
  if (!form || !fb) return;

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    fb.textContent = "";
    fb.className = "form-feedback";
    submit.disabled = true;

    const payload = Object.fromEntries(new FormData(form).entries());
    try {
      const res = await fetch("/api/contact", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const json = await res.json();
      if (res.ok && json.ok) {
        fb.textContent = json.message;
        fb.classList.add("is-ok");
        form.reset();
        showToast("Message sent.");
      } else {
        fb.textContent = json.error || "Please review your details.";
        fb.classList.add("is-err");
      }
    } catch {
      fb.textContent = "Unable to send right now. Please email directly.";
      fb.classList.add("is-err");
    } finally {
      submit.disabled = false;
    }
  });
}
