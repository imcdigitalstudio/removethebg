/* Realistic 3D hero: a glass perfume bottle in a dark studio with soft-box reflections.
   Loads after the page is usable; the still photo stays for slow phones and when WebGL is off. */
(() => {
  const stage = document.getElementById('stage');
  if (!stage) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const mem = navigator.deviceMemory, cores = navigator.hardwareConcurrency;
  if ((mem && mem <= 2) || (cores && cores <= 2 && (!mem || mem < 4))) return;
  const root = document.body.dataset.root || './';
  const load = src => new Promise((res, rej) => { const s = document.createElement('script'); s.src = src; s.onload = res; s.onerror = rej; document.head.appendChild(s); });

  const build = () => {
    const T = THREE;
    const box = document.createElement('div'); box.className = 'hero3d';
    const canvas = document.createElement('canvas'); canvas.setAttribute('aria-label', 'A glass perfume bottle in 3D, drag to look around'); box.appendChild(canvas); stage.prepend(box);
    const renderer = new T.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
    renderer.outputEncoding = T.sRGBEncoding; renderer.toneMapping = T.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
    renderer.shadowMap.enabled = true; renderer.shadowMap.type = T.PCFSoftShadowMap;
    const scene = new T.Scene();
    const camera = new T.PerspectiveCamera(28, 1, .1, 60);

    // reflections: a small dark "room" with three soft boxes, turned into an environment map
    const env = new T.Scene(); env.background = new T.Color(0x07080b);
    const panel = (w, h, x, y, z, ry, c, k) => { const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ color: new T.Color(c).multiplyScalar(k), side: T.DoubleSide })); m.position.set(x, y, z); m.rotation.y = ry; env.add(m); };
    panel(7, 9, -9, 3, 2, Math.PI / 2.6, 0xffffff, 6); panel(3, 10, 9, 2, -3, -Math.PI / 2.2, 0xffd6c4, 5); panel(10, 2.2, 0, 9, 0, 0, 0xffffff, 3.5); panel(6, 6, 0, 1, -10, 0, 0xbfe6ff, 2);
    env.children[2].rotation.x = Math.PI / 2;
    const pm = new T.PMREMGenerator(renderer); const envMap = pm.fromScene(env, 0.02).texture; scene.environment = envMap;

    // lights: warm key with soft shadow, cool rim
    const key = new T.SpotLight(0xfff1e6, 1.5, 40, .5, .7, 1); key.position.set(-6, 9, 6); key.castShadow = true; key.shadow.mapSize.set(1024, 1024); key.shadow.bias = -.0004; key.shadow.radius = 6; scene.add(key);
    const rim = new T.DirectionalLight(0x58c8ff, 1.1); rim.position.set(7, 3, -6); scene.add(rim);
    const warm = new T.DirectionalLight(0xff8a50, .9); warm.position.set(-7, 2, -5); scene.add(warm);

    // platform
    const stageMat = new T.MeshStandardMaterial({ color: 0x0c0e13, roughness: .3, metalness: .7, envMapIntensity: .35 });
    const plat = new T.Mesh(new T.CylinderGeometry(2.6, 2.7, .18, 96), stageMat); plat.position.y = -1.67; plat.receiveShadow = true; scene.add(plat);
    const ring = new T.Mesh(new T.TorusGeometry(2.63, .012, 8, 128), new T.MeshBasicMaterial({ color: 0xff8a50 })); ring.rotation.x = Math.PI / 2; ring.position.y = -1.575; scene.add(ring);

    // bottle
    const bottle = new T.Group(); scene.add(bottle);
    const rr = (w, h, r) => { const s = new T.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h); s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y); return s; };
    const slab = (w, h, d, r, bev) => { const g = new T.ExtrudeGeometry(rr(w, h, r), { depth: d, bevelEnabled: true, bevelSize: bev, bevelThickness: bev, bevelSegments: 10, curveSegments: 28 }); g.translate(0, 0, -d / 2); return g; };
    const glass = new T.MeshPhysicalMaterial({ color: 0xdcecf7, metalness: 0, roughness: .02, transparent: true, opacity: .13, envMapIntensity: 2.6, clearcoat: 1, clearcoatRoughness: 0, side: T.DoubleSide, depthWrite: false });
    const base = new T.MeshPhysicalMaterial({ color: 0xcfe3f1, metalness: 0, roughness: .04, transparent: true, opacity: .32, envMapIntensity: 2.2, clearcoat: 1, side: T.DoubleSide });
    const liquidM = new T.MeshPhysicalMaterial({ color: 0xb8470a, metalness: 0, roughness: .1, transparent: true, opacity: .96, envMapIntensity: 1.1, clearcoat: 1, emissive: 0x4a1600, emissiveIntensity: .5 });
    const body = new T.Mesh(slab(2.0, 2.3, .9, .36, .22), glass); body.position.y = -.35; bottle.add(body);
    const floor = new T.Mesh(slab(2.0, .5, .9, .2, .22), base); floor.position.y = -1.37; bottle.add(floor);
    const liquid = new T.Mesh(slab(1.58, 1.62, .55, .3, .16), liquidM); liquid.position.y = -.24; bottle.add(liquid);
    const neck = new T.Mesh(new T.CylinderGeometry(.34, .4, .42, 48), base); neck.position.y = .93; bottle.add(neck);
    const collar = new T.Mesh(new T.CylinderGeometry(.5, .5, .2, 64), new T.MeshStandardMaterial({ color: 0xd9dde3, metalness: 1, roughness: .18, envMapIntensity: 1.6 })); collar.position.y = 1.2; bottle.add(collar);
    const cap = new T.Mesh(new T.CylinderGeometry(.46, .46, 1.0, 64), new T.MeshPhysicalMaterial({ color: 0x050507, metalness: .1, roughness: .22, clearcoat: 1, clearcoatRoughness: .08, envMapIntensity: .55 })); cap.position.y = 1.8; bottle.add(cap);
    const rim2 = new T.Mesh(new T.TorusGeometry(.46, .018, 12, 64), new T.MeshStandardMaterial({ color: 0xff9a66, metalness: 1, roughness: .25 })); rim2.rotation.x = Math.PI / 2; rim2.position.y = 1.3; bottle.add(rim2);
    // label on the front of the liquid
    const lc = document.createElement('canvas'); lc.width = 512; lc.height = 512; const lg = lc.getContext('2d');
    lg.fillStyle = '#f4efe7'; lg.fillRect(0, 0, 512, 512); lg.strokeStyle = '#1b1b1f'; lg.lineWidth = 6; lg.strokeRect(22, 22, 468, 468);
    lg.fillStyle = '#1b1b1f'; lg.textAlign = 'center'; lg.font = '600 64px "Manrope Variable", Manrope, sans-serif'; lg.fillText('NO. 07', 256, 250); lg.font = '500 28px "Manrope Variable", Manrope, sans-serif'; lg.fillText('EAU DE PARFUM', 256, 305); lg.fillRect(176, 330, 160, 3); lg.fillText('50 ML', 256, 380);
    const lt = new T.CanvasTexture(lc); lt.encoding = T.sRGBEncoding; lt.anisotropy = 8;
    const label = new T.Mesh(new T.PlaneGeometry(1.0, 1.0), new T.MeshStandardMaterial({ map: lt, roughness: .6, metalness: 0 })); label.position.set(0, -.3, .45); bottle.add(label);
    bottle.traverse(o => { if (o.isMesh && o !== label) { o.castShadow = true; } });
    bottle.position.y = -.55; bottle.scale.setScalar(.92);

    // camera orbit + drag
    let az = -.5, el = .16, tAz = az, tEl = el, drag = false, lx = 0, ly = 0, auto = !reduce, last = 0;
    const R = 11;
    const place = () => { camera.position.set(Math.sin(az) * Math.cos(el) * R, Math.sin(el) * R + .2, Math.cos(az) * Math.cos(el) * R); camera.lookAt(0, -.15, 0); };
    canvas.style.touchAction = 'pan-y';
    canvas.addEventListener('pointerdown', e => { drag = true; lx = e.clientX; ly = e.clientY; canvas.setPointerCapture(e.pointerId); canvas.style.cursor = 'grabbing'; });
    canvas.addEventListener('pointermove', e => { if (!drag) return; tAz -= (e.clientX - lx) * .008; tEl = Math.max(-.05, Math.min(.5, tEl + (e.clientY - ly) * .004)); lx = e.clientX; ly = e.clientY; });
    ['pointerup', 'pointercancel'].forEach(t => canvas.addEventListener(t, () => { drag = false; canvas.style.cursor = 'grab'; }));
    canvas.style.cursor = 'grab';
    const size = () => { const w = box.clientWidth, h = box.clientHeight; if (!w || !h) return; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); };
    new ResizeObserver(size).observe(box); size();
    let visible = true; new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(stage);
    const frame = t => {
      requestAnimationFrame(frame);
      if (!visible || document.hidden) return;
      const dt = Math.min(.05, (t - last) / 1000 || .016); last = t;
      if (auto && !drag) tAz += dt * .22;
      az += (tAz - az) * .08; el += (tEl - el) * .08;
      place(); renderer.render(scene, camera);
    };
    place(); renderer.render(scene, camera); requestAnimationFrame(frame);
    stage.classList.add('live');
  };

  const start = async () => {
    try { if (!window.THREE) await load(root + 'assets/vendor/three.min.js'); build(); }
    catch (e) { const b = stage.querySelector('.hero3d'); if (b) b.remove(); /* the still image stays */ }
  };
  const go = () => (window.requestIdleCallback || setTimeout)(start, { timeout: 1500 });
  if (document.readyState === 'complete') go(); else addEventListener('load', go);
})();
