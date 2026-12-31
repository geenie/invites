#!/usr/bin/env node
/* Traces one kolam from img/ganapati_kolam.jpg into vector strokes (src/kolam-trace.json).
   The picture is only read, never changed. Needs puppeteer-core and Chrome:  node tools/trace_kolam.js
   Region = the top-right kolam on the sheet (x 440..625, y 150..400 in the 640x1136 picture). */
const puppeteer = require('puppeteer-core');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..');
const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

const server = http.createServer((q, r) => {
  const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, {'Content-Type': f.endsWith('.jpg') ? 'image/jpeg' : 'text/html'}); fs.createReadStream(f).pipe(r);
}).listen(0, async () => {
  const port = server.address().port;
  const browser = await puppeteer.launch({executablePath: CHROME, headless: 'new'});
  const page = await browser.newPage();
  await page.goto(`http://localhost:${port}/tools/trace_kolam.js`).catch(() => {});
  const out = await page.evaluate(async (src, region) => {
    const S = 4;                                           // work at 4x for smooth outlines
    const im = new Image(); im.src = src; await im.decode();
    const [rx, ry, rw, rh] = region, W = rw * S, H = rh * S;
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
    const cx = cv.getContext('2d', {willReadFrequently: true}); cx.imageSmoothingQuality = 'high';
    cx.drawImage(im, rx, ry, rw, rh, 0, 0, W, H);
    const px = cx.getImageData(0, 0, W, H).data;
    const T = 125;
    let m = new Uint8Array(W * H);
    for (let i = 0; i < W * H; i++) m[i] = Math.min(px[i*4+1], px[i*4+2]) > T ? 1 : 0;

    // connected components (8-neighbour)
    const lab = new Int32Array(W * H), comps = []; let n = 0;
    for (let i = 0; i < W * H; i++) if (m[i] && !lab[i]) {
      n++; const st = [i]; lab[i] = n; let area = 0, x0 = W, x1 = 0, y0 = H, y1 = 0, sx = 0, sy = 0;
      while (st.length) { const p = st.pop(); const x = p % W, y = (p / W) | 0; area++; sx += x; sy += y;
        if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y;
        for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) { const nx = x + dx, ny = y + dy; if (nx < 0 || ny < 0 || nx >= W || ny >= H) continue; const q = ny * W + nx; if (m[q] && !lab[q]) { lab[q] = n; st.push(q); } } }
      comps.push({id: n, area, x0, x1, y0, y1, cx: sx / area, cy: sy / area});
    }
    const keepLine = new Set(), dotsAll = [];
    const maxArea = Math.max(...comps.map(c => c.area));
    for (const c of comps) {
      const bw = c.x1 - c.x0 + 1, bh = c.y1 - c.y0 + 1;
      if (c.area < 60) continue;                                           // specks
      if (c.area < 1500 && bw < 60 && bh < 60 && c.area / (bw * bh) > .55) dotsAll.push({x: c.cx / S, y: c.cy / S, r: Math.sqrt(c.area / Math.PI) / S});
      else if (c.area > maxArea * .02) keepLine.add(c.id);
    }
    let lx0 = W, lx1 = 0, ly0 = H, ly1 = 0;
    for (const c of comps) if (keepLine.has(c.id)) { lx0 = c.x0; lx1 = c.x1; ly0 = c.y0; ly1 = c.y1; }
    const dots = dotsAll.filter(d => d.x * S > lx0 && d.x * S < lx1 && d.y * S > ly0 && d.y * S < ly1);
    const sk = new Uint8Array(W * H);
    for (let i = 0; i < W * H; i++) if (keepLine.has(lab[i])) sk[i] = 1;

    // Zhang-Suen thinning
    const idx = (x, y) => y * W + x;
    let changed = true;
    while (changed) { changed = false;
      for (let pass = 0; pass < 2; pass++) { const rm = [];
        for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) { const i = idx(x, y); if (!sk[i]) continue;
          const p2 = sk[i-W], p3 = sk[i-W+1], p4 = sk[i+1], p5 = sk[i+W+1], p6 = sk[i+W], p7 = sk[i+W-1], p8 = sk[i-1], p9 = sk[i-W-1];
          const B = p2+p3+p4+p5+p6+p7+p8+p9; if (B < 2 || B > 6) continue;
          const A = (!p2&&p3)+(!p3&&p4)+(!p4&&p5)+(!p5&&p6)+(!p6&&p7)+(!p7&&p8)+(!p8&&p9)+(!p9&&p2); if (A !== 1) continue;
          if (pass === 0) { if (p2*p4*p6 || p4*p6*p8) continue; } else { if (p2*p4*p8 || p2*p6*p8) continue; }
          rm.push(i); }
        if (rm.length) changed = true; for (const i of rm) sk[i] = 0; } }

    // graph tracing
    const nb = i => { const x = i % W, y = (i / W) | 0, r = []; for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) { if (!dx && !dy) continue; const nx = x + dx, ny = y + dy; if (nx < 0 || ny < 0 || nx >= W || ny >= H) continue; if (sk[idx(nx, ny)]) r.push(idx(nx, ny)); } return r; };
    const deg = new Uint8Array(W * H); const pts = [];
    // degree by crossing number (robust against staircase pixels): 1 = free end, 2 = along a line, >=3 = junction
    for (let i = 0; i < W * H; i++) if (sk[i]) {
      const o = [-W, -W+1, 1, W+1, W, W-1, -1, -W-1].map(d => sk[i + d] || 0);
      const B = o.reduce((a, b) => a + b, 0); let A = 0; for (let k = 0; k < 8; k++) if (!o[k] && o[(k + 1) % 8]) A++;
      deg[i] = B <= 1 ? 1 : (A >= 3 ? A : 2); pts.push(i); }
    const isNode = i => deg[i] !== 2;
    // merge adjacent junction pixels into clusters
    const cl = new Int32Array(W * H); let cn = 0; const clusters = [];
    for (const i of pts) if (deg[i] >= 3 && !cl[i]) { cn++; const st = [i]; cl[i] = cn; let sx = 0, sy = 0, k = 0;
      while (st.length) { const p = st.pop(); sx += p % W; sy += (p / W) | 0; k++; for (const q of nb(p)) if (deg[q] >= 3 && !cl[q]) { cl[q] = cn; st.push(q); } }
      clusters[cn] = {x: sx / k, y: sy / k}; }
    const nodeKey = i => cl[i] ? 'c' + cl[i] : 'p' + i;
    const nodePos = i => cl[i] ? clusters[cl[i]] : {x: i % W, y: (i / W) | 0};
    const visited = new Uint8Array(W * H); const edges = [];
    function walk(start, first) {
      const line = [nodePos(start)]; let prev = start, cur = first;
      while (true) {
        if (cl[cur] || deg[cur] === 1) { line.push(nodePos(cur)); return {a: nodeKey(start), b: nodeKey(cur), line}; }
        if (visited[cur]) return null;
        visited[cur] = 1; line.push({x: cur % W, y: (cur / W) | 0});
        const adj = (a, b) => Math.abs((a % W) - (b % W)) <= 1 && Math.abs(((a / W) | 0) - ((b / W) | 0)) <= 1;
        let nx = nb(cur).filter(q => q !== prev && (isNode(q) || !visited[q]) && !(cl[q] && cl[q] === cl[prev]) && !(adj(q, prev) && !isNode(q)));
        if (!nx.length) nx = nb(cur).filter(q => q !== prev && isNode(q));
        nx.sort((a, b) => (isNode(b) ? 1 : 0) - (isNode(a) ? 1 : 0));
        if (!nx.length) return {a: nodeKey(start), b: 'end', line};
        prev = cur; cur = nx[0];
      }
    }
    for (const i of pts) if (isNode(i)) for (const q of nb(i)) { if (cl[i] && cl[q] === cl[i]) continue; if (visited[q] && !isNode(q)) continue; const e = walk(i, q); if (e && e.line.length > 1) edges.push(e); }
    // a closed loop with no nodes
    const covered = new Uint8Array(W * H);
    for (const e of edges) for (const p of e.line) { const px0 = Math.round(p.x), py0 = Math.round(p.y); for (let dy = -2; dy <= 2; dy++) for (let dx = -2; dx <= 2; dx++) covered[idx(Math.min(W-1, Math.max(0, px0 + dx)), Math.min(H-1, Math.max(0, py0 + dy)))] = 1; }
    for (const i of pts) if (!visited[i] && !covered[i] && !isNode(i)) { const e = walk(i, nb(i)[0]); if (e && e.line.length > 30) edges.push(e); }

    // prune short spurs (edges ending in a free end)
    const len = l => { let s = 0; for (let i = 1; i < l.length; i++) s += Math.hypot(l[i].x - l[i-1].x, l[i].y - l[i-1].y); return s; };
    const endCount = {}; for (const e of edges) { endCount[e.a] = (endCount[e.a] || 0) + 1; endCount[e.b] = (endCount[e.b] || 0) + 1; }
    const kept = edges.filter(e => { const free = (endCount[e.a] === 1 || e.b === 'end' || endCount[e.b] === 1); return !(free && len(e.line) < 36); });

    // simplify (Douglas-Peucker) and smooth (Catmull-Rom -> cubic)
    const rdp = (p, eps) => { if (p.length < 3) return p; let dmax = 0, ix = 0; const a = p[0], b = p[p.length - 1], dx = b.x - a.x, dy = b.y - a.y, L = Math.hypot(dx, dy) || 1;
      for (let i = 1; i < p.length - 1; i++) { const d = Math.abs(dy * p[i].x - dx * p[i].y + b.x * a.y - b.y * a.x) / L; if (d > dmax) { dmax = d; ix = i; } }
      if (dmax > eps) { const l = rdp(p.slice(0, ix + 1), eps), r = rdp(p.slice(ix), eps); return l.slice(0, -1).concat(r); } return [a, b]; };
    const f = v => Math.round(v / S * 10) / 10;
    const smooth = e => { let l = e.line.map((p, i, a) => { if (i === 0 || i === a.length - 1) return p; let sx = 0, sy = 0, k = 0; for (let j = Math.max(0, i - 4); j <= Math.min(a.length - 1, i + 4); j++) { sx += a[j].x; sy += a[j].y; k++; } return {x: sx / k, y: sy / k}; }); return rdp(l, 3.2); };
    const lines = kept.map(e => ({e, l: smooth(e)}));
    // close small gaps: a free end is extended to the nearest other free end (meeting halfway) or to the nearest point of another stroke
    const ec = {}; for (const e of kept) { ec[e.a] = (ec[e.a] || 0) + 1; ec[e.b] = (ec[e.b] || 0) + 1; }
    const ends = []; lines.forEach((o, i) => { if (o.e.b === 'end' || ec[o.e.b] === 1) ends.push({i, at: 'b'}); if (ec[o.e.a] === 1) ends.push({i, at: 'a'}); });
    const GAP = 11 * S, pt = (o, at) => at === 'a' ? o.l[0] : o.l[o.l.length - 1];
    const done = new Set();
    for (const en of ends) { const key = en.i + en.at; if (done.has(key)) continue; const o = lines[en.i], p = pt(o, en.at);
      let best = null, bd = GAP;
      for (const f of ends) { if (f.i === en.i || done.has(f.i + f.at)) continue; const q = pt(lines[f.i], f.at), d = Math.hypot(p.x - q.x, p.y - q.y); if (d < bd) { bd = d; best = {f, q, free: true}; } }
      if (!best) lines.forEach((o2, j) => { if (j === en.i) return; for (let k = 0; k < o2.l.length; k++) { const q = o2.l[k], d = Math.hypot(p.x - q.x, p.y - q.y); if (d < bd) { bd = d; best = {q, free: false}; } } });
      if (!best) continue;
      if (best.free) { const m = {x: (p.x + best.q.x) / 2, y: (p.y + best.q.y) / 2}; (en.at === 'a' ? o.l.unshift(m) : o.l.push(m)); const o2 = lines[best.f.i]; (best.f.at === 'a' ? o2.l.unshift(m) : o2.l.push(m)); done.add(key); done.add(best.f.i + best.f.at); }
      else { (en.at === 'a' ? o.l.unshift(best.q) : o.l.push(best.q)); done.add(key); } }
    const paths = lines.map(({e, l}) => {
      let d = `M${f(l[0].x)} ${f(l[0].y)}`;
      for (let i = 0; i < l.length - 1; i++) { const p0 = l[i-1] || l[i], p1 = l[i], p2 = l[i+1], p3 = l[i+2] || l[i+1];
        const c1 = {x: p1.x + (p2.x - p0.x) / 6, y: p1.y + (p2.y - p0.y) / 6}, c2 = {x: p2.x - (p3.x - p1.x) / 6, y: p2.y - (p3.y - p1.y) / 6};
        d += `C${f(c1.x)} ${f(c1.y)} ${f(c2.x)} ${f(c2.y)} ${f(p2.x)} ${f(p2.y)}`; }
      const ll = len(l) / S; let sx = 0, sy = 0; for (const p of l) { sx += p.x; sy += p.y; }
      return {d, len: Math.round(ll), cx: Math.round(sx / l.length / S), cy: Math.round(sy / l.length / S)};
    });
    // stroke width estimate
    let thick = 0, k = 0; for (let i = 0; i < W * H; i += 7) if (keepLine.has(lab[i])) { thick++; } 
    const totalSkel = pts.length; const strokeW = Math.round((thick * 7) / Math.max(1, totalSkel) / S * 10) / 10;
    return {w: rw, h: rh, strokeW, paths, dots, stats: {comps: comps.length, lineComps: keepLine.size, skeletonPx: totalSkel, edges: edges.length, kept: kept.length}};
  }, '/img/ganapati_kolam.jpg', [440, 150, 190, 250]);
  fs.writeFileSync(path.join(ROOT, 'src', 'kolam-trace.json'), JSON.stringify(out));
  console.log(JSON.stringify(out.stats), 'strokeW≈', out.strokeW, 'dots', out.dots.length, 'size', out.w + 'x' + out.h);
  await browser.close(); server.close();
});
