// Aking Lupa — small interactive bits. No tracking beyond Google Analytics (if enabled).
(function () {
  "use strict";

  // Copy buttons: <button class="copy-btn" data-copy="#id">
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

  // Checklist: saved on this device only (localStorage).
  var list = document.querySelector("[data-checklist]");
  if (list) {
    var KEY = "akinglupa-checklist-v1";
    var boxes = list.querySelectorAll("input[type=checkbox]");
    var bar = document.querySelector("[data-progress]");
    var count = document.querySelector("[data-count]");
    var saved = {};
    try { saved = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { saved = {}; }
    function update() {
      var n = 0;
      boxes.forEach(function (b) {
        var li = b.closest("li");
        if (b.checked) { n++; li.classList.add("done"); } else { li.classList.remove("done"); }
      });
      if (bar) bar.style.width = Math.round((n / boxes.length) * 100) + "%";
      if (count) count.textContent = n + " of " + boxes.length + " done";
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
      boxes.forEach(function (b) { b.checked = false; });
      saved = {};
      try { localStorage.removeItem(KEY); } catch (e) {}
      update();
    });
    var print = document.querySelector("[data-print]");
    if (print) print.addEventListener("click", function () { window.print(); });
    update();
  }
})();
