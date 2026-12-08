/* 3D hero: the photo's background peels away in strips, leaving the cutout. Starts after the page is usable. */
(() => {
  const stage = document.getElementById('stage');
  if (!stage) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const mem = navigator.deviceMemory, cores = navigator.hardwareConcurrency;
  const weak = (mem && mem <= 2) || (cores && cores <= 2 && (!mem || mem < 4));
  if (reduce || weak) return;

  const start = () => {
    if (!window.THREE) return;
    const canvas = document.createElement('canvas');
    canvas.setAttribute('aria-hidden', 'true');
    let renderer;
    try { renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true }); } catch (e) { return; }
    stage.prepend(canvas);
    renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
    renderer.outputEncoding = THREE.sRGBEncoding;
    const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(32, 1, .1, 100);
    camera.position.set(0, 0, 9);
    const group = new THREE.Group(); scene.add(group);
    const W = 4.2, H = W * 667 / 1000, loader = new THREE.TextureLoader();
    const tex = src => { const t = loader.load(src); t.encoding = THREE.sRGBEncoding; t.anisotropy = 4; return t; };
    const origTex = tex(stage.dataset.orig), cutTex = tex(stage.dataset.cut);

    const cc = document.createElement('canvas'); cc.width = cc.height = 256; const cx = cc.getContext('2d');
    for (let y = 0; y < 16; y++) for (let x = 0; x < 16; x++) { cx.fillStyle = (x + y) % 2 ? '#2a2e38' : '#1b1e26'; cx.fillRect(x * 16, y * 16, 16, 16); }
    const checkTex = new THREE.CanvasTexture(cc); checkTex.wrapS = checkTex.wrapT = THREE.RepeatWrapping; checkTex.repeat.set(W / H * 1.6, 1.6);
    const gc = document.createElement('canvas'); gc.width = gc.height = 256; const gx = gc.getContext('2d');
    const gr = gx.createLinearGradient(0, 0, 256, 256); gr.addColorStop(0, '#f6d5c3'); gr.addColorStop(1, '#e9a48a'); gx.fillStyle = gr; gx.fillRect(0, 0, 256, 256);
    const gradTex = new THREE.CanvasTexture(gc);

    const plane = (map, z, color) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(W, H), new THREE.MeshBasicMaterial({ map, color: color || 0xffffff, transparent: true, opacity: 0, depthWrite: false })); m.position.z = z; group.add(m); return m; };
    const checker = plane(checkTex, -.02), white = plane(null, -.015, 0xffffff), grad = plane(gradTex, -.01);
    const frame = new THREE.Mesh(new THREE.PlaneGeometry(W + .12, H + .12), new THREE.MeshBasicMaterial({ color: 0x3b82ff, transparent: true, opacity: 0 }));
    frame.position.z = -.03; group.add(frame);

    const N = 14, strips = [];
    for (let i = 0; i < N; i++) {
      const g = new THREE.PlaneGeometry(W / N, H, 1, 1), uv = g.attributes.uv, u0 = i / N, u1 = (i + 1) / N;
      for (let k = 0; k < uv.count; k++) uv.setX(k, uv.getX(k) === 0 ? u0 : u1);
      uv.needsUpdate = true;
      const piv = new THREE.Group();
      piv.add(new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map: origTex, transparent: true, side: THREE.DoubleSide, depthWrite: false })));
      piv.position.set(-W / 2 + (i + .5) * W / N, 0, .005); group.add(piv); strips.push(piv);
    }
    const cut = plane(cutTex, .02); cut.material.opacity = 1;

    const pg = new THREE.BufferGeometry(), P = 200, pos = new Float32Array(P * 3);
    for (let i = 0; i < P; i++) { pos[i * 3] = (Math.random() - .5) * 9; pos[i * 3 + 1] = (Math.random() - .5) * 7; pos[i * 3 + 2] = (Math.random() - .5) * 5 - 1; }
    pg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    const dots = new THREE.Points(pg, new THREE.PointsMaterial({ color: 0x9db8ff, size: .025, transparent: true, opacity: .55 }));
    scene.add(dots);

    const resize = () => { const r = stage.getBoundingClientRect(); renderer.setSize(r.width, r.height, false); camera.aspect = r.width / r.height; camera.fov = r.width < 420 ? 40 : 32; camera.updateProjectionMatrix(); };
    resize(); addEventListener('resize', resize);
    let mx = 0, my = 0;
    addEventListener('pointermove', e => { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; });

    const chip = document.getElementById('chipText'), chipBox = document.getElementById('chip');
    const label = t => { if (chip && chip.textContent !== t) { chipBox.style.opacity = 0; setTimeout(() => { chip.textContent = t; chipBox.style.opacity = 1; }, 250); } };
    const ease = t => t < 0 ? 0 : t > 1 ? 1 : t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
    const seg = (t, a, b) => ease((t - a) / (b - a));
    const CYCLE = 11, t0 = performance.now();
    let visible = true;
    new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(stage);
    const still = stage.querySelector('.still'); if (still) still.style.opacity = 0;

    const loop = now => {
      requestAnimationFrame(loop);
      if (!visible || document.hidden) return;
      const t = ((now - t0) / 1000) % CYCLE, back = seg(t, 9.4, 10.8);
      strips.forEach((s, i) => {
        const st = 1.4 + i * .07, p = seg(t, st, st + 1.1) * (1 - back), dir = i < N / 2 ? -1 : 1;
        s.rotation.y = dir * p * 1.35; s.rotation.z = dir * p * .25; s.position.z = .005 - p * 2.6;
        s.position.y = p * (i % 2 ? .5 : -.4);
        s.position.x = -W / 2 + (i + .5) * W / N + dir * p * (1.2 + Math.abs(i - N / 2) * .12);
        s.children[0].material.opacity = 1 - p * .95;
      });
      const showCheck = seg(t, 2.2, 3.2) * (1 - seg(t, 9.2, 10));
      checker.material.opacity = showCheck;
      white.material.opacity = seg(t, 5.2, 5.9) * (1 - seg(t, 7, 7.7));
      grad.material.opacity = seg(t, 7, 7.7) * (1 - seg(t, 9.2, 10));
      frame.material.opacity = showCheck * .35;
      const lift = seg(t, 3, 4) * (1 - back);
      cut.position.z = .02 + lift * .45 + Math.sin(now / 900) * .04 * lift;
      if (t < 1.4) label('Original photo'); else if (t < 3.4) label('Removing background…'); else if (t < 5.2) label('Transparent PNG');
      else if (t < 7) label('Pure white, marketplace ready'); else if (t < 9.4) label('Any background you like'); else label('Original photo');
      group.rotation.y += ((-.32 + mx * .5 + Math.sin(now / 3200) * .08) - group.rotation.y) * .05;
      group.rotation.x += ((.08 + my * .3) - group.rotation.x) * .05;
      group.position.y = Math.sin(now / 1400) * .06;
      dots.rotation.y = now / 40000;
      renderer.render(scene, camera);
    };
    requestAnimationFrame(loop);
  };
  const go = () => (window.requestIdleCallback || setTimeout)(start, { timeout: 1500 });
  if (document.readyState === 'complete') go(); else addEventListener('load', go);
})();
