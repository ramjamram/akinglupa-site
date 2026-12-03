// Aking Lupa — small interactive bits. No frameworks.
(function () {
  "use strict";
  document.documentElement.classList.add("js");

  // ---------- Navigation ----------
  var nav = document.getElementById("site-nav");
  var menuBtn = document.querySelector(".menu-btn");
  function setMenu(open) {
    if (!nav || !menuBtn) return;
    nav.classList.toggle("is-open", open);
    menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    menuBtn.querySelector(".menu-label").textContent = open ? "Close" : "Menu";
  }
  if (menuBtn) menuBtn.addEventListener("click", function () {
    setMenu(menuBtn.getAttribute("aria-expanded") !== "true");
  });

  var subs = Array.prototype.slice.call(document.querySelectorAll(".has-sub"));
  function closeSubs(except) {
    subs.forEach(function (li) {
      if (li === except) return;
      li.classList.remove("open");
      var b = li.querySelector(".sub-toggle");
      if (b) b.setAttribute("aria-expanded", "false");
    });
  }
  subs.forEach(function (li) {
    var btn = li.querySelector(".sub-toggle");
    btn.addEventListener("click", function () {
      var open = btn.getAttribute("aria-expanded") !== "true";
      closeSubs(li);
      li.classList.toggle("open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    li.addEventListener("focusout", function (ev) {
      if (ev.relatedTarget && !li.contains(ev.relatedTarget)) {
        li.classList.remove("open"); btn.setAttribute("aria-expanded", "false");
      }
    });
  });
  document.addEventListener("click", function (ev) {
    subs.forEach(function (li) { if (!li.contains(ev.target)) { li.classList.remove("open"); li.querySelector(".sub-toggle").setAttribute("aria-expanded", "false"); } });
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key !== "Escape") return;
    var openLi = subs.filter(function (li) { return li.classList.contains("open"); })[0];
    if (openLi) { closeSubs(); openLi.querySelector(".sub-toggle").focus(); return; }
    if (menuBtn && menuBtn.getAttribute("aria-expanded") === "true") { setMenu(false); menuBtn.focus(); }
  });

  // ---------- Copy buttons ----------
  document.querySelectorAll(".copy-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var target = document.querySelector(btn.getAttribute("data-copy"));
      if (!target) return;
      var text = target.innerText;
      var done = function () {
        var old = btn.textContent;
        btn.setAttribute("data-copied", "");
        btn.textContent = "Copied!";
        setTimeout(function () { btn.textContent = old; btn.removeAttribute("data-copied"); }, 1800);
      };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done, function () { fallback(text); done(); });
      } else { fallback(text); done(); }
    });
  });
  function fallback(text) {
    var ta = document.createElement("textarea");
    ta.value = text; ta.setAttribute("readonly", ""); ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta); ta.select();
    try { document.execCommand("copy"); } catch (e) {}
    document.body.removeChild(ta);
  }

  // ---------- Checklist (saved in this browser only, localStorage) ----------
  // Same storage key and item ids as before, so earlier ticks carry over.
  var list = document.querySelector("[data-checklist]");
  if (list) {
    var KEY = "akinglupa-checklist-v1";
    var boxes = list.querySelectorAll("input[type=checkbox]");
    var have = list.querySelectorAll("input[data-kind=have]");
    var ver = list.querySelectorAll("input[data-kind=verify]");
    var saved = {};
    try { saved = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { saved = {}; }
    function count(nodes) { var n = 0; nodes.forEach(function (b) { if (b.checked) n++; }); return n; }
    function update() {
      var h = count(have), v = count(ver), t = have.length;
      var hb = document.querySelector("[data-progress=have]"), vb = document.querySelector("[data-progress=verify]");
      if (hb) hb.style.width = Math.round(h / t * 100) + "%";
      if (vb) vb.style.width = Math.round(v / t * 100) + "%";
      var hc = document.querySelector("[data-count=have]"), vc = document.querySelector("[data-count=verify]");
      if (hc) hc.textContent = h + " of " + t;
      if (vc) vc.textContent = v + " of " + t;
    }
    boxes.forEach(function (b) {
      b.checked = !!saved[b.id];
      b.addEventListener("change", function () {
        saved[b.id] = b.checked;
        try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch (e) {}
        update();
      });
    });
    var reset = document.querySelector("[data-reset]");
    if (reset) reset.addEventListener("click", function () {
      if (!window.confirm || window.confirm("Clear all ticks saved in this browser?")) {
        boxes.forEach(function (b) { b.checked = false; });
        saved = {};
        try { localStorage.removeItem(KEY); } catch (e) {}
        update();
      }
    });
    var print = document.querySelector("[data-print]");
    if (print) print.addEventListener("click", function () { window.print(); });
    update();
  }
})();
