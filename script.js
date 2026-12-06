(function () {
  // Mobile menu
  var header = document.querySelector(".site-header");
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  function setOpen(open) {
    if (!header || !toggle) return;
    header.classList.toggle("open", open);
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
  }
  if (toggle) toggle.addEventListener("click", function () { setOpen(!header.classList.contains("open")); });
  if (nav) nav.addEventListener("click", function (e) { if (e.target.tagName === "A") setOpen(false); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") setOpen(false); });

  // Gallery lightbox with previous/next, arrow keys and swipe
  var items = Array.prototype.slice.call(document.querySelectorAll(".js-lightbox"));
  if (!items.length) return;
  var lb = document.createElement("div");
  lb.className = "lightbox";
  lb.hidden = true;
  lb.setAttribute("role", "dialog");
  lb.setAttribute("aria-modal", "true");
  lb.setAttribute("aria-label", "Enlarged photo");
  lb.innerHTML =
    '<button type="button" class="lb-btn lightbox-close" aria-label="Close photo">&times;</button>' +
    '<button type="button" class="lb-btn lb-prev" aria-label="Previous photo">&#8249;</button>' +
    '<button type="button" class="lb-btn lb-next" aria-label="Next photo">&#8250;</button>' +
    '<img class="lightbox-image" alt="">' +
    '<p class="lightbox-caption"></p><p class="lightbox-count"></p>';
  document.body.appendChild(lb);
  var img = lb.querySelector(".lightbox-image"), cap = lb.querySelector(".lightbox-caption"),
      cnt = lb.querySelector(".lightbox-count"), closeBtn = lb.querySelector(".lightbox-close");
  var idx = 0, last = null;

  function show(i) {
    idx = (i + items.length) % items.length;
    var t = items[idx];
    img.src = t.getAttribute("data-full");
    img.alt = t.getAttribute("data-alt") || "";
    cap.textContent = t.getAttribute("data-caption") || "";
    cnt.textContent = (idx + 1) + " of " + items.length;
  }
  function open(i, trigger) {
    last = trigger; show(i); lb.hidden = false;
    document.body.classList.add("lightbox-open"); closeBtn.focus();
  }
  function close() {
    lb.hidden = true; document.body.classList.remove("lightbox-open"); img.removeAttribute("src");
    if (last && last.focus) last.focus();
  }
  items.forEach(function (b, i) { b.addEventListener("click", function () { open(i, b); }); });
  closeBtn.addEventListener("click", close);
  lb.querySelector(".lb-prev").addEventListener("click", function () { show(idx - 1); });
  lb.querySelector(".lb-next").addEventListener("click", function () { show(idx + 1); });
  lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
  document.addEventListener("keydown", function (e) {
    if (lb.hidden) return;
    if (e.key === "Escape") { e.preventDefault(); close(); }
    else if (e.key === "ArrowLeft") show(idx - 1);
    else if (e.key === "ArrowRight") show(idx + 1);
  });
  var x0 = null;
  lb.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener("touchend", function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1));
    x0 = null;
  });
})();
