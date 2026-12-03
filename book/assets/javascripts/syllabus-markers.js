/* Syllabus markers (3 Dec 2026): colour the menu headings of the grouped pages (made by hooks/syllabus_markers.py). */
(function () {
  document.querySelectorAll(".md-nav__link").forEach(function (el) {
    var t = el.textContent.trim();
    if (t.indexOf("Further study (not in syllabus)") === 0) el.classList.add("syl-navhead", "syl-navhead--further");
    if (t === "Sometimes asked") el.classList.add("syl-navhead", "syl-navhead--sometimes");
  });
})();
