/* 3D hero: the cut-out product on a live 3D podium, the camera gently circling, the scene
   changing every few seconds. Starts after the page is usable; the still image stays for slow phones. */
(() => {
  const stage = document.getElementById('stage');
  if (!stage) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const mem = navigator.deviceMemory, cores = navigator.hardwareConcurrency;
  if ((mem && mem <= 2) || (cores && cores <= 2 && (!mem || mem < 4))) return;
  const root = document.body.dataset.root || './';
  const SCENES = ['white marble podium, soft morning light, leaf shadows', 'luxury black and gold, dramatic', 'pastel pink cylinder with spheres', 'wooden table, warm sunset, window shadows', 'diwali marble podium, gold, diyas, candle light'];
  const chip = document.getElementById('chipText');
  const load = src => new Promise((res, rej) => { const s = document.createElement('script'); s.src = src; s.onload = res; s.onerror = rej; document.head.appendChild(s); });
  const img = src => new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = rej; i.src = src; });
  const start = async () => {
    try {
      if (!window.THREE) await load(root + 'assets/vendor/three.min.js');
      if (!window.createStudio) await load(stage.dataset.studio || root + 'assets/js/studio.js');
      const cut = await img(stage.dataset.product || stage.dataset.cut);
      const cv = document.createElement('canvas'); cv.width = cut.naturalWidth; cv.height = cut.naturalHeight; cv.getContext('2d').drawImage(cut, 0, 0);
      const box = document.createElement('div'); box.className = 'hero3d';
      const canvas = document.createElement('canvas'); canvas.setAttribute('aria-label', 'Product on a 3D podium, drag to look around'); box.appendChild(canvas); stage.prepend(box);
      const st = createStudio(); st.init(canvas, box); st.state.k = .9;
      let i = 0; st.setProduct(cv); const show = () => { st.applyPrompt(SCENES[i]); if (chip) chip.textContent = 'Prompt: ' + SCENES[i].split(',')[0]; i = (i + 1) % SCENES.length; };
      show(); st.spin(!reduce); stage.classList.add('live');
      if (!reduce) setInterval(() => { if (!document.hidden) show(); }, 4200);
    } catch (e) { /* the still image stays */ }
  };
  const go = () => (window.requestIdleCallback || setTimeout)(start, { timeout: 1500 });
  if (document.readyState === 'complete') go(); else addEventListener('load', go);
})();
