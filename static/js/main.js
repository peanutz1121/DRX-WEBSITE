const menu = document.querySelector(".menu"), links = document.querySelector("#links");
const setMenu = open => { links.classList.toggle("open", open); menu.setAttribute("aria-expanded", open); };
menu.onclick = () => setMenu(!links.classList.contains("open"));
links.onclick = () => setMenu(false);
addEventListener("keydown", e => e.key === "Escape" && setMenu(false));

const hero = document.querySelector(".hero"), video = hero.querySelector(".bg");
if (matchMedia("(prefers-reduced-motion: reduce)").matches) video.pause();
else {
  const fx = hero.querySelector(".fx"), count = innerWidth < 700 ? 10 : 24;
  for (let n = 0; n < count; n++) {
    const p = document.createElement("i");
    p.textContent = n % 2 ? "♥" : "✦";
    p.style.cssText = `left:${Math.random() * 100}%;font-size:${10 + Math.random() * 18}px;animation-duration:${8 + Math.random() * 10}s;animation-delay:-${Math.random() * 15}s`;
    fx.append(p);
  }
  hero.addEventListener("pointermove", e => {
    if (e.pointerType !== "mouse") return;
    const x = e.clientX / innerWidth - .5, y = e.clientY / innerHeight - .5;
    hero.querySelectorAll("[data-depth]").forEach(el => {
      el.style.setProperty("--x", `${x * el.dataset.depth}px`);
      el.style.setProperty("--y", `${y * el.dataset.depth}px`);
    });
  });
  const copy = hero.querySelector(".copy");
  addEventListener("scroll", () => { if (innerWidth > 900 && scrollY < innerHeight) copy.style.translate = `0 ${scrollY * .18}px`; }, { passive: true });
  new IntersectionObserver(([e]) => e.isIntersecting ? video.play().catch(() => {}) : video.pause()).observe(hero);
}

const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
document.documentElement.classList.add("js");
const seen = new IntersectionObserver(list => list.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add("in"); seen.unobserve(e.target); }
}), { threshold: .15 });
document.querySelectorAll(".reveal").forEach(el => seen.observe(el));
if (!still) {
  const snow = document.querySelector(".snow");
  for (let n = 0; n < (innerWidth < 700 ? 18 : 45); n++) {
    const f = document.createElement("i");
    f.textContent = "❄";
    f.style.cssText = `left:${Math.random() * 100}%;font-size:${8 + Math.random() * 14}px;animation-duration:${7 + Math.random() * 9}s;animation-delay:-${Math.random() * 15}s`;
    snow.append(f);
  }
  document.querySelectorAll(".tilt").forEach(c => {
    c.addEventListener("pointermove", e => {
      if (e.pointerType !== "mouse") return;
      const r = c.getBoundingClientRect();
      c.style.transform = `perspective(700px) rotateX(${(.5 - (e.clientY - r.top) / r.height) * 8}deg) rotateY(${((e.clientX - r.left) / r.width - .5) * 8}deg)`;
    });
    c.addEventListener("pointerleave", () => c.style.transform = "");
  });
}

// hidden admin login: the small dot in the footer
const dot = document.querySelector(".admin-dot"), dlg = document.querySelector("#admin-dialog");
if (dot && dlg && dlg.showModal) {
  dot.addEventListener("click", e => { e.preventDefault(); dlg.showModal(); dlg.querySelector("input").focus(); });
  dlg.querySelector(".x").onclick = () => dlg.close();
  dlg.addEventListener("click", e => { if (e.target === dlg) dlg.close(); });
}

// background music: starts only when the visitor taps play (browsers block autoplay)
const songsEl = document.querySelector("#songs-data");
if (songsEl) {
  const songs = JSON.parse(songsEl.textContent), $ = id => document.querySelector("#" + id),
        box = $("player"), label = $("pl-title"), toggle = $("pl-toggle"), vol = $("pl-vol"),
        seek = $("pl-seek"), cur = $("pl-cur"), dur = $("pl-dur"), audio = new Audio();
  let i = 0, fails = 0, dragging = false;
  const store = (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} },
        read = k => { try { return localStorage.getItem(k); } catch (e) { return null; } },
        fmt = t => isFinite(t) ? Math.floor(t / 60) + ":" + String(Math.floor(t % 60)).padStart(2, "0") : "0:00";
  audio.preload = "metadata";
  const name = s => s.title + (s.artist ? " – " + s.artist : "");
  const load = () => {
    audio.src = songs[i].src; label.textContent = name(songs[i]);
    seek.value = 0; seek.max = 0; seek.disabled = true; cur.textContent = dur.textContent = "0:00";
    document.querySelectorAll("#pl-songs button").forEach(b => b.classList.toggle("on", +b.dataset.i === i));
  };
  const sync = () => {  // one button: ▶ play / ⏸ pause (keeps the position)
    toggle.textContent = audio.paused ? "▶" : "⏸";
    toggle.setAttribute("aria-label", audio.paused ? "Play music" : "Pause music");
    box.classList.toggle("playing", !audio.paused);
  };
  const play = () => audio.play().catch(() => {});
  const pick = n => { i = (n + songs.length) % songs.length; load(); play(); };
  const setVol = v => { v = Math.min(100, Math.max(0, v)); vol.value = v; audio.volume = v / 100; store("drx-vol", v); };
  const setMin = m => { box.classList.toggle("min", m); $("pl-fab").setAttribute("aria-expanded", !m); store("drx-min", m ? "1" : "0"); };

  // searchable song list
  const ul = $("pl-songs"), search = $("pl-search");
  const draw = () => {
    const q = search.value.trim().toLowerCase();
    ul.textContent = "";
    songs.forEach((s, n) => {
      if (q && !(s.title + " " + s.artist).toLowerCase().includes(q)) return;
      const li = document.createElement("li"), b = document.createElement("button"), sm = document.createElement("small");
      b.dataset.i = n; b.textContent = s.title; b.className = n === i ? "on" : "";
      sm.textContent = s.artist; if (s.artist) b.append(sm);
      b.onclick = () => pick(n);
      li.append(b); ul.append(li);
    });
    if (!ul.children.length) { const li = document.createElement("li"); li.className = "none"; li.textContent = "No songs found"; ul.append(li); }
  };
  search.oninput = draw;
  $("pl-listbtn").onclick = () => {
    const box2 = $("pl-listbox"), open = box2.hidden;
    box2.hidden = !open; $("pl-listbtn").setAttribute("aria-expanded", open);
    if (open) search.focus();
  };

  setVol(Number(read("drx-vol") ?? 70));
  setMin(read("drx-min") !== "0");
  box.hidden = false; draw(); load(); sync();

  toggle.onclick = () => audio.paused ? play() : audio.pause();
  $("pl-next").onclick = () => { const was = !audio.paused; i = (i + 1) % songs.length; load(); was && play(); };
  $("pl-prev").onclick = () => { const was = !audio.paused; i = (i - 1 + songs.length) % songs.length; load(); was && play(); };
  $("pl-down").onclick = () => setVol(+vol.value - 10);
  $("pl-up").onclick = () => setVol(+vol.value + 10);
  vol.oninput = () => setVol(+vol.value);
  $("pl-fab").onclick = () => { setMin(false); toggle.focus(); };
  $("pl-min").onclick = () => { setMin(true); $("pl-fab").focus(); };

  // choose the play time
  const meta = () => { if (isFinite(audio.duration)) { seek.max = Math.floor(audio.duration); seek.disabled = false; dur.textContent = fmt(audio.duration); } };
  audio.onloadedmetadata = audio.ondurationchange = meta;
  audio.ontimeupdate = () => { if (!dragging) { seek.value = audio.currentTime; cur.textContent = fmt(audio.currentTime); } };
  seek.oninput = () => { dragging = true; cur.textContent = fmt(+seek.value); };
  seek.onchange = () => { audio.currentTime = +seek.value; dragging = false; };

  audio.onended = () => { i = (i + 1) % songs.length; load(); play(); };
  audio.onplaying = () => fails = 0;
  audio.onerror = () => { if (++fails < songs.length) { i = (i + 1) % songs.length; load(); play(); } };
  audio.onplay = audio.onpause = sync;
}
