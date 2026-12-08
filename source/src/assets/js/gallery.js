/* Renders the Prompt Studio gallery in the visitor's browser (no image files needed). */
(() => {
  const figs = [...document.querySelectorAll('[data-scene]')];
  if (!figs.length) return;
  const root = document.body.dataset.root || './';
  const load = src => new Promise((res, rej) => { const s = document.createElement('script'); s.src = src; s.onload = res; s.onerror = rej; document.head.appendChild(s); });
  const run = async () => {
    try {
      if (!window.THREE) await load(root + 'assets/vendor/three.min.js');
      if (!window.createStudio) await load(root + 'assets/js/studio.js');
      const box = document.createElement('div');
      box.style.cssText = 'position:fixed;left:-9999px;top:0;width:640px;height:640px';
      const cv = document.createElement('canvas'); box.appendChild(cv); document.body.appendChild(box);
      const st = createStudio(); st.init(cv, box); st.pause(true);
      st.setProduct(st.sampleProduct());
      for (const img of figs) {
        st.applyPrompt(img.dataset.scene);
        const blob = await st.toBlob(640);
        img.src = URL.createObjectURL(blob);
        img.classList.add('ready');
        await new Promise(r => setTimeout(r, 30));
      }
      st.dispose(); box.remove();
    } catch (e) { /* placeholders stay */ }
  };
  const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); (window.requestIdleCallback || setTimeout)(run, { timeout: 1200 }); } }, { rootMargin: '300px' });
  figs.forEach(f => io.observe(f));
})();
