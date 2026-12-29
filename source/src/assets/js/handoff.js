/* Home page: opens a photo handed over by a free tool (/free-tools/), e.g. "Make the background pure white" on the
   Amazon checker. The tool keeps the photo in this browser's IndexedDB; nothing is uploaded until the editor runs.
   ?fix=amazon presets white background, square 1:1 and 85% product size, then adds the photo as usual
   (the free-trial form and credit rules still apply). */
(function () {
  var fix = new URLSearchParams(location.search).get('fix');
  if (!fix || !window.indexedDB) return;
  function preset() {
    if (fix !== 'amazon') return;
    var w = document.querySelector('[data-bg="white"]'); if (w) w.click();
    var r = document.getElementById('ratio'); if (r) { r.value = 'square'; r.dispatchEvent(new Event('change')); }
    var f = document.getElementById('fill'); if (f) { f.value = 85; f.dispatchEvent(new Event('input')); }
    var fm = document.getElementById('format'); if (fm) fm.value = 'jpg';
  }
  function go() {
    var rq = indexedDB.open('rtbg-handoff', 1);
    rq.onupgradeneeded = function () { rq.result.createObjectStore('f'); };
    rq.onsuccess = function () {
      var db = rq.result, get = db.transaction('f', 'readonly').objectStore('f').get('photo');
      get.onsuccess = function () {
        var v = get.result;
        preset();
        try { history.replaceState(null, '', location.pathname + location.hash); } catch (e) {}
        if (!v || !v.file || Date.now() - (v.at || 0) > 3600000 || !window.RTBG || !RTBG.addFiles) return;
        var file = v.file instanceof File ? v.file : new File([v.file], v.name || 'photo.jpg', { type: v.file.type });
        var app = document.getElementById('app'); if (app) app.scrollIntoView();
        RTBG.addFiles([file]);
        db.transaction('f', 'readwrite').objectStore('f').delete('photo');
      };
    };
  }
  if (document.readyState === 'complete') setTimeout(go, 50); else addEventListener('load', function () { setTimeout(go, 50); });
})();
