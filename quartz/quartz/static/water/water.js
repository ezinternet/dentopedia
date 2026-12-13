/*
 * 첫 화면 물방울 유리 효과 (Dentopedia 홈 전용)
 * - quartz/components/scripts/waterglass.inline.ts 가 홈(slug=index)에 들어올 때 start(), 떠날 때 stop()을 부른다.
 * - 끄려면 아래 ENABLED 를 false 로 바꾸고 커밋하면 된다(파일 삭제 불필요).
 */
(() => {
const ENABLED = true;

window.__waterGlass = { start };

function start() {
  if (!ENABLED || !window.html2canvas) return () => {};
  let off = false; try { off = localStorage.getItem('water-off') === '1'; } catch (e) {}
  const canvas = document.createElement('canvas'); canvas.id = 'water'; canvas.setAttribute('aria-hidden', 'true');
  const btn = document.createElement('button'); btn.id = 'water-toggle'; btn.type = 'button';
  btn.innerHTML = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 2.7c-3.4 4.6-6 8.2-6 11.3a6 6 0 0 0 12 0c0-3.1-2.6-6.7-6-11.3z" fill="currentColor"/></svg>';
  document.body.append(canvas, btn);
  const P = { on: !off, rain: 0.25, lens: 0.6 };
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const gl = canvas.getContext('webgl', { premultipliedAlpha: true, alpha: true, antialias: false });
  const listeners = [];
  const on = (t, ev, fn, opt) => { t.addEventListener(ev, fn, opt); listeners.push([t, ev, fn, opt]); };
  let raf = 0, alive = true;
  const setBtn = () => { btn.setAttribute('aria-pressed', String(P.on)); btn.title = P.on ? '물방울 효과 끄기' : '물방울 효과 켜기'; btn.setAttribute('aria-label', btn.title); canvas.style.opacity = P.on ? 1 : 0; };
  setBtn();
  on(btn, 'click', () => { P.on = !P.on; try { localStorage.setItem('water-off', P.on ? '0' : '1'); } catch (e) {} setBtn(); if (P.on) recapture(0); });
  const stop = () => {
    alive = false; cancelAnimationFrame(raf);
    for (const [t, ev, fn, opt] of listeners) t.removeEventListener(ev, fn, opt);
    const lose = gl && gl.getExtension('WEBGL_lose_context'); if (lose) lose.loseContext();
    canvas.remove(); btn.remove();
  };
  if (!gl) { stop(); return () => {}; }

  // ── 셰이더 ──
  const vsField = `attribute vec2 aCorner;attribute vec4 aDrop;uniform vec2 uRes;varying vec2 vLocal;
  void main(){vLocal=aCorner;vec2 p=aDrop.xy+aCorner*vec2(aDrop.z,aDrop.z*aDrop.w);
  vec2 c=p/uRes*2.0-1.0;gl_Position=vec4(c.x,-c.y,0.0,1.0);}`;
  const fsField = `precision mediump float;varying vec2 vLocal;
  void main(){float d=dot(vLocal,vLocal);if(d>1.0)discard;float h=1.0-d;gl_FragColor=vec4(h*h*0.62,0.0,0.0,1.0);}`;
  const vsFull = `attribute vec2 aPos;varying vec2 vUv;void main(){vUv=aPos*0.5+0.5;gl_Position=vec4(aPos,0.0,1.0);}`;
  const fsGlass = `precision highp float;varying vec2 vUv;
  uniform sampler2D uField,uSnap;uniform vec2 uFieldTexel,uRes;uniform float uShift,uLens,uDark,uHas;
  void main(){
    float h=texture2D(uField,vUv).r;
    float thr=0.2;
    if(h<thr-0.04){
      // 방울 아래쪽에 옅은 그림자
      float sh=texture2D(uField,vUv+vec2(-uFieldTexel.x*1.5,uFieldTexel.y*3.0)).r;
      float s=smoothstep(thr-0.08,thr+0.1,sh)*mix(0.13,0.3,uDark);
      if(s<0.004)discard;
      gl_FragColor=vec4(0.0,0.0,0.0,s);return;
    }
    float hx=texture2D(uField,vUv+vec2(uFieldTexel.x,0.0)).r-texture2D(uField,vUv-vec2(uFieldTexel.x,0.0)).r;
    float hy=texture2D(uField,vUv+vec2(0.0,uFieldTexel.y)).r-texture2D(uField,vUv-vec2(0.0,uFieldTexel.y)).r;
    vec3 n=normalize(vec3(-hx*7.0,-hy*7.0,1.0));
    float body=smoothstep(thr-0.04,thr+0.06,h);
    float thick=clamp((h-thr)*2.4,0.0,1.0);
    // 화면 좌표(위가 0) → 스냅샷 좌표, 스크롤 이동분 보정
    vec2 px=vec2(vUv.x,1.0-vUv.y)*uRes;
    vec2 off=vec2(n.x,-n.y)*(3.0+16.0*uLens)*(0.4+thick);
    vec2 base=px+vec2(0.0,uShift);
    vec3 col;
    if(uHas>0.5){
      vec2 d=off*0.035;
      col.r=texture2D(uSnap,(base-off-d)/uRes).r;
      col.g=texture2D(uSnap,(base-off)/uRes).g;
      col.b=texture2D(uSnap,(base-off+d)/uRes).b;
    } else col=vec3(mix(0.97,0.09,uDark));
    // 가장자리 어둡게(굴절 경계), 아래쪽 집광, 위쪽 하이라이트
    float rim=pow(1.0-n.z,1.6);
    col*=1.0-rim*mix(0.42,0.3,uDark);
    vec3 L=normalize(vec3(-0.45,0.6,0.66));
    float spec=pow(max(dot(n,L),0.0),60.0);
    float glint=pow(max(dot(n,normalize(vec3(0.35,-0.55,0.75))),0.0),18.0)*0.22;
    col+=vec3(spec*0.7+glint*0.6);
    gl_FragColor=vec4(col*body,body);
  }`;
  function sh(type, src) { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw gl.getShaderInfoLog(s); return s; }
  function prog(v, f) { const p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, v)); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, f)); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw gl.getProgramInfoLog(p); return p; }
  let pField, pGlass;
  try { pField = prog(vsField, fsField); pGlass = prog(vsFull, fsGlass); } catch (e) { stop(); return () => {}; }
  const U = (p, n) => gl.getUniformLocation(p, n);

  const fullBuf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, fullBuf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const MAXD = 700, STRIDE = 6;
  const dropData = new Float32Array(MAXD * 6 * STRIDE);
  const dropBuf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, dropBuf);
  gl.bufferData(gl.ARRAY_BUFFER, dropData.byteLength, gl.DYNAMIC_DRAW);

  function tex() { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); return t; }
  const snapTex = tex();
  const fieldTex = tex(); const fieldFb = gl.createFramebuffer();
  let W = 1, H = 1, dpr = 1, fw = 1, fh = 1;
  function resize() {
    W = innerWidth; H = innerHeight; dpr = Math.min(2, devicePixelRatio || 1);
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    fw = Math.max(1, Math.round(W * 0.6)); fh = Math.max(1, Math.round(H * 0.6));
    gl.bindTexture(gl.TEXTURE_2D, fieldTex);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, fw, fh, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
    gl.bindFramebuffer(gl.FRAMEBUFFER, fieldFb);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, fieldTex, 0);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  }
  resize();

  // ── 페이지 스냅샷 (굴절될 배경) ──
  let hasSnap = 0, snapY = 0, busy = false, again = false, snapTimer = 0;
  const isDark = () => document.documentElement.getAttribute('saved-theme') === 'dark';
  async function capture() {
    if (busy) { again = true; return; }
    if (!alive) return; busy = true;
    const y = scrollY;
    try {
      const shot = await html2canvas(document.body, {
        x: scrollX, y, width: W, height: H, windowWidth: W, windowHeight: H,
        scale: Math.min(1.5, dpr), useCORS: true, logging: false,
        backgroundColor: getComputedStyle(document.body).backgroundColor,
        ignoreElements: el => el.id === 'water' || el.id === 'water-toggle' || el.tagName === 'IFRAME',
        onclone: doc => { // 배너 SVG는 웹폰트가 빠지므로 미리 그린 이미지로 대체
          const svg = doc.querySelector('article svg[viewBox="0 0 1200 300"]');
          if (svg) {
            const img = doc.createElement('img'); img.src = new URL('static/water/banner.png', document.baseURI).href; img.style.cssText = svg.getAttribute('style'); svg.replaceWith(img);
          }
        }
      });
      gl.bindTexture(gl.TEXTURE_2D, snapTex);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, shot);
      if (!alive) return; hasSnap = 1; snapY = y;
    } catch (e) { /* 캡처 실패 시 물방울만 표시 */ }
    busy = false;
    if (again) { again = false; capture(); }
  }
  const recapture = (ms = 220) => { clearTimeout(snapTimer); snapTimer = setTimeout(() => { if (alive) capture(); }, ms); };

  // ── 물방울 시뮬레이션 ──
  let seed = 7121;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const drops = [];
  function add(x, y, r, vx = 0, vy = 0) { if (drops.length >= MAXD) return null; const d = { x, y, r, vx, vy, hold: rnd() * 2, slip: 1, t: rnd() * 2, trail: 0, die: false }; drops.push(d); return d; }
  const size = () => { const u = rnd(); return u < 0.55 ? 4 + rnd() * 4 : u < 0.88 ? 8 + rnd() * 6 : 14 + rnd() * 9; };
  function seedDrops() { drops.length = 0; const n = Math.round(W * H / 9000); for (let i = 0; i < n; i++) add(rnd() * W, rnd() * H, size()); }
  seedDrops();

  const grid = new Map();
  function step(dt) {
    if (P.rain > 0 && !reduced && drops.length < 420) {
      let n = dt * (0.6 + 22 * P.rain * P.rain) * (W * H / 1e6);
      while (n > 0) { if (rnd() < n) add(rnd() * W, rnd() * H, size()); n--; }
    }
    grid.clear();
    for (let i = drops.length - 1; i >= 0; i--) {
      const d = drops[i];
      if (d.die) d.r *= Math.exp(-dt * 7);
      else if (d.r < 4.5) d.r -= dt * 0.04;
      if (d.r < 2.2 || d.y - d.r > H + 20) { drops[i] = drops[drops.length - 1]; drops.pop(); continue; }
      if (d.r > 17 && !reduced) {
        d.t -= dt; if (d.t < 0) { d.slip = rnd() < 0.25 ? 0.05 : 0.4 + rnd() * 0.6; d.t = 0.25 + rnd() * 1.2; }
        const vt = Math.min(380, (d.r - 16) * (d.r - 16) * 5 + 18) * d.slip;
        d.vy += (vt - d.vy) * Math.min(1, dt * 5);
        d.vx += ((rnd() - 0.5) * 40 - d.vx * 2) * dt;
        d.trail += d.vy * dt;
        if (d.trail > d.r * 1.8 && d.r > 17) { // 미끄러지며 작은 방울을 남김
          d.trail = 0; const tr = 3 + rnd() * 2.5;
          const t = add(d.x + (rnd() - 0.5) * d.r * 0.4, d.y - d.r * 0.9, tr); if (t) t.hold = 99;
          d.r = Math.cbrt(Math.max(1, d.r ** 3 - tr ** 3));
        }
      } else { d.vx *= Math.exp(-dt * 5); d.vy *= Math.exp(-dt * 5); }
      d.x += d.vx * dt; d.y += d.vy * dt;
      const k = (d.x >> 5) + (d.y >> 5) * 4096; let c = grid.get(k); if (!c) grid.set(k, c = []); c.push(d);
    }
    // 닿은 방울끼리 합쳐짐 (부피 보존)
    for (const d of drops) {
      if (d.r <= 0) continue;
      const cx = d.x >> 5, cy = d.y >> 5;
      for (let oy = -1; oy <= 1; oy++) for (let ox = -1; ox <= 1; ox++) {
        const c = grid.get(cx + ox + (cy + oy) * 4096); if (!c) continue;
        for (const e of c) {
          if (e === d || e.r <= 0 || e.r > d.r || (e.r === d.r && e.x <= d.x)) continue;
          const dx = e.x - d.x, dy = e.y - d.y, rr = (d.r + e.r) * 0.78;
          if (dx * dx + dy * dy < rr * rr) {
            const a = d.r ** 3, b = e.r ** 3, s = a + b;
            d.x = (d.x * a + e.x * b) / s; d.y = (d.y * a + e.y * b) / s; d.vy = (d.vy * a + e.vy * b) / s;
            d.r = Math.cbrt(s); e.r = 0;
          }
        }
      }
    }
    for (let i = drops.length - 1; i >= 0; i--) if (drops[i].r <= 0) { drops[i] = drops[drops.length - 1]; drops.pop(); }
  }
  function fill() {
    let n = 0;
    const corners = [-1, -1, 1, -1, -1, 1, -1, 1, 1, -1, 1, 1];
    for (const d of drops) {
      if (n >= MAXD) break;
      const st = 1 + Math.min(0.55, Math.max(0, d.vy) / 380);
      const r = d.r * 1.55;
      for (let c = 0; c < 6; c++) {
        const o = (n * 6 + c) * STRIDE;
        dropData[o] = corners[c * 2]; dropData[o + 1] = corners[c * 2 + 1];
        dropData[o + 2] = d.x; dropData[o + 3] = d.y - (st - 1) * d.r * 0.5; dropData[o + 4] = r; dropData[o + 5] = st;
      }
      n++;
    }
    return n;
  }

  // ── 렌더 ──
  const aCorner = gl.getAttribLocation(pField, 'aCorner'), aDrop = gl.getAttribLocation(pField, 'aDrop'), aPos = gl.getAttribLocation(pGlass, 'aPos');
  function draw() {
    const n = fill();
    gl.bindFramebuffer(gl.FRAMEBUFFER, fieldFb); gl.viewport(0, 0, fw, fh);
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.useProgram(pField); gl.uniform2f(U(pField, 'uRes'), W, H);
    gl.bindBuffer(gl.ARRAY_BUFFER, dropBuf); gl.bufferSubData(gl.ARRAY_BUFFER, 0, dropData.subarray(0, n * 6 * STRIDE));
    gl.enableVertexAttribArray(aCorner); gl.vertexAttribPointer(aCorner, 2, gl.FLOAT, false, STRIDE * 4, 0);
    gl.enableVertexAttribArray(aDrop); gl.vertexAttribPointer(aDrop, 4, gl.FLOAT, false, STRIDE * 4, 8);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE);
    gl.drawArrays(gl.TRIANGLES, 0, n * 6);
    gl.disableVertexAttribArray(aCorner); gl.disableVertexAttribArray(aDrop);
    gl.disable(gl.BLEND);

    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, canvas.width, canvas.height);
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.useProgram(pGlass);
    gl.bindBuffer(gl.ARRAY_BUFFER, fullBuf); gl.enableVertexAttribArray(aPos); gl.vertexAttribPointer(aPos, 2, gl.FLOAT, false, 0, 0);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, fieldTex);
    gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, snapTex);
    gl.uniform1i(U(pGlass, 'uField'), 0); gl.uniform1i(U(pGlass, 'uSnap'), 1);
    gl.uniform2f(U(pGlass, 'uFieldTexel'), 1 / fw, 1 / fh); gl.uniform2f(U(pGlass, 'uRes'), W, H);
    gl.uniform1f(U(pGlass, 'uShift'), scrollY - snapY); gl.uniform1f(U(pGlass, 'uLens'), P.lens);
    gl.uniform1f(U(pGlass, 'uDark'), isDark() ? 1 : 0); gl.uniform1f(U(pGlass, 'uHas'), hasSnap);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    gl.disableVertexAttribArray(aPos);
  }
  let last = 0;
  function loop(now) {
    const dt = Math.min(0.05, last ? (now - last) / 1000 : 0.016); last = now;
    if (P.on && document.visibilityState === 'visible') { step(dt); draw(); }
    if (alive) raf = requestAnimationFrame(loop);
  }

  // ── 상호작용: 포인터가 지나가면 방울이 밀리고, 클릭하면 튐 ──
  let px = -1, py = -1;
  on(window, 'pointermove', e => {
    const x = e.clientX, y = e.clientY, sp = Math.hypot(x - px, y - py); px = x; py = y;
    if (!P.on || sp < 1) return;
    for (const d of drops) { const dx = d.x - x, dy = d.y - y, q = dx * dx + dy * dy; if (q < 2500 && q > 1) { const l = Math.sqrt(q), f = (1 - l / 50) * Math.min(1, sp / 12) * 60; d.vx += dx / l * f; d.vy += dy / l * f; } }
  }, { passive: true });
  on(window, 'pointerdown', e => {
    if (!P.on || btn.contains(e.target)) return;
    for (let i = 0; i < 18; i++) { const a = rnd() * 6.283, s = 120 + rnd() * 420; add(e.clientX, e.clientY, 3 + rnd() * 4, Math.cos(a) * s, Math.sin(a) * s); }
  }, { passive: true });

  if (reduced) P.rain = 0;

  on(window, 'scroll', () => recapture(180), { passive: true });
  on(window, 'resize', () => { resize(); recapture(300); });
  on(document, 'toggle', () => recapture(400), true);
  const mo = new MutationObserver(() => recapture(120)); mo.observe(document.documentElement, { attributes: true, attributeFilter: ['saved-theme'] }); listeners.push([{ removeEventListener: () => mo.disconnect() }]);
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => { if (alive) setTimeout(capture, 250); });
  raf = requestAnimationFrame(loop);
  return stop;
}
})();
