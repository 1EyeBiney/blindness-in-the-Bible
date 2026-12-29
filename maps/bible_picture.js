/* bible_picture.js - AudioMaps: a picture of the journey for sighted people, drawn while the sound plays.
   A painted map with the whole route in dark brown, the current leg in red and a marker that travels with the sound,
   beside a painting and the words of each stop. It is hidden from screen readers and makes no sound.
   bible_app.js calls open, stop, travel, near, settle and close. Without the pictures, a plain drawn map is shown. */
AMAP.picture = (() => {
    const box = document.getElementById('picture'), MI = 69.05, C = AMAP.cityGeo;
    const INK = '#2e2016', RED = '#b3261e', GOLD = '#f0a818', CREAM = '#fff6e0';
    // The journeys that have paintings: one for each stop, as pictures/stop_01.jpg and so on.
    const PAINTED = { ministry: 33 };
    // The painted maps: west, south, east and north edges. The same frames as in tools/map_guides.js.
    const FRAMES = [
        { id: 'land', at: [34.05269, 31.15, 36.32731, 33.71] },
        { id: 'galilee', at: [35.24066, 32.515, 35.72934, 33.065] },
        { id: 'judea', at: [35.09233, 31.54, 35.60767, 32.12] },
    ];
    const still = matchMedia('(prefers-reduced-motion: reduce)');
    let M, tour, tracks, ends, frames, canvas, g, parts, i = -1, view, aim, move = null, spoken = null, running = false, last = 0;

    // ---------- Shapes ----------
    // Rounds the corners of a line, keeping its ends.
    function soften(pts, times = 3) {
        for (; times && pts.length > 2; times--) pts = [pts[0], ...pts.slice(1).flatMap((b, k) => { const a = pts[k]; return [[a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25], [a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75]]; }), pts[pts.length - 1]];
        return pts;
    }
    const ease = t => t < 0.5 ? 2 * t * t : 1 - (2 - 2 * t) ** 2 / 2;
    const inside = (p, f, edge) => p[0] > f.x0 + edge * f.w && p[0] < f.x1 - edge * f.w && p[1] > f.y0 + edge * f.h && p[1] < f.y1 - edge * f.h;
    // The closest painted map that holds the whole leg to a stop, or else the whole land.
    function frameFor(k) {
        const pts = k < 0 ? null : [ends[k], ...(tracks[k] ? tracks[k].pts : [])];
        return pts && frames.slice(1).find(f => pts.every(p => inside(p, f, 0.05))) || frames[0];
    }

    // ---------- Opening and closing ----------
    function build() {
        const el = (tag, name) => { const e = document.createElement(tag); if (name) e.className = name; return e; };
        canvas = el('canvas'); g = canvas.getContext('2d');
        const panel = el('div'); panel.id = 'panel';
        parts = { img: el('img'), part: el('p', 'part'), name: el('p', 'name'), story: el('p', 'story'), ref: el('p', 'ref'), near: el('p', 'near') };
        parts.img.alt = '';
        parts.img.onerror = () => { parts.img.hidden = true; };
        panel.append(...Object.values(parts));
        box.append(canvas, panel);
        new ResizeObserver(wake).observe(canvas);
    }
    function open(map, t, at) {
        if (!PAINTED[t.id]) return close();
        if (!canvas) build();
        M = map; tour = t;
        const [w, s, e, n] = map.box, kx = MI * Math.cos((s + n) / 2 * Math.PI / 180), xy = p => [(p[0] - (w + e) / 2) * kx, (p[1] - (s + n) / 2) * MI];
        frames = FRAMES.map(f => {
            const [x0, y0] = xy(f.at), [x1, y1] = xy(f.at.slice(2)), old = frames && frames.find(o => o.id === f.id), img = old ? old.img : new Image();
            if (!old) { img.onload = wake; img.src = `pictures/map_${f.id}.jpg`; }
            return { id: f.id, img, x0, y0, x1, y1, w: x1 - x0, h: y1 - y0 };
        });
        tracks = t.legs.map(l => l && C.track(soften(l.pts)));
        ends = t.stops.map(q => map.places[q.at].p);
        box.hidden = false;
        box.parentElement.classList.add('wide');
        view = null;
        stop(at);
        box.parentElement.scrollIntoView({ block: 'start' });      // the whole picture, with the buttons under it
    }
    function close() {
        box.hidden = true;
        box.parentElement.classList.remove('wide');
        tour = null; move = null; spoken = null;
    }

    // ---------- Following the sound ----------
    function painting(k) { return `pictures/stop_${String(k + 1).padStart(2, '0')}.jpg`; }
    function stop(k) {
        if (!tour) return;
        i = k; move = null; spoken = null;
        const f = frameFor(k), q = tour.stops[k];
        aim = { x: (f.x0 + f.x1) / 2, y: (f.y0 + f.y1) / 2, h: f.h };
        if (!view || still.matches) view = { ...aim };
        let part = ''; for (let j = k; j >= 0 && !part; j--) part = tour.stops[j].part || '';
        parts.part.textContent = q ? `${part ? part + ' · ' : ''}Stop ${k + 1} of ${tour.stops.length}` : `${tour.stops.length} stops`;
        parts.name.textContent = q ? M.places[q.at].name : tour.name;
        parts.story.textContent = q ? q.text : 'Press the Right arrow key, or the Next stop button below, to begin.';
        parts.ref.textContent = q ? q.ref : '';
        parts.near.textContent = '';
        parts.img.hidden = false;
        const src = painting(Math.max(0, k));
        if (parts.img.getAttribute('src') !== src) parts.img.src = src;
        if (k + 1 < tour.stops.length) new Image().src = painting(k + 1);
        wake();
    }
    // Travels the leg that is being heard: the one into this stop, or, going back, the one out of it.
    // It sets off after wait seconds, while the stop is announced.
    function travel(leg, back, seconds, wait = 0) {
        if (!tour) return;
        const k = tour.legs.indexOf(leg);
        if (k < 0) return;
        if (back) { const f = frameFor(k); aim = { x: (f.x0 + f.x1) / 2, y: (f.y0 + f.y1) / 2, h: f.h }; if (still.matches) view = { ...aim }; }
        move = { k, back, start: performance.now() + wait * 1000, ms: seconds * 1000, t: 0 };
        wake();
    }
    // Shows the landmark whose name is being spoken.
    function near(q, words) {
        if (!tour) return;
        spoken = { q, start: performance.now() };
        const b = document.createElement('b');
        b.textContent = q.name;
        parts.near.replaceChildren('Nearby: ', b, `, ${words}`);
        wake();
    }
    // The sound has been stopped, so everything goes to where it was heading.
    function settle() {
        if (!tour) return;
        if (move) move.t = 1;
        spoken = null;
        parts.near.textContent = '';
        wake();
    }

    // ---------- Drawing ----------
    function wake() { if (!running && tour) { running = true; last = performance.now(); requestAnimationFrame(tick); } }
    function tick(now) {
        running = false;
        if (!tour) return;
        const pull = still.matches ? 1 : 1 - Math.exp(-(now - last) / 220);
        last = now;
        for (const key of ['x', 'y', 'h']) view[key] += (aim[key] - view[key]) * pull;
        const settled = Math.abs(aim.h - view.h) + Math.abs(aim.x - view.x) + Math.abs(aim.y - view.y) < 0.02;
        if (settled) view = { ...aim };
        if (move && move.t < 1) move.t = still.matches ? 1 : Math.max(0, Math.min(1, (now - move.start) / move.ms));
        draw(now);
        const pulse = spoken && !still.matches && now - spoken.start < 1500;
        if (!settled || (move && move.t < 1) || pulse) { running = true; requestAnimationFrame(tick); }
    }
    function draw(now) {
        const wide = canvas.clientWidth, tall = canvas.clientHeight, dpr = Math.min(2, devicePixelRatio || 1);
        if (!wide) return;
        if (canvas.width !== Math.round(wide * dpr) || canvas.height !== Math.round(tall * dpr)) { canvas.width = Math.round(wide * dpr); canvas.height = Math.round(tall * dpr); }
        const k = tall / view.h, u = tall / 800, to = p => [(p[0] - view.x) * k + wide / 2, (view.y - p[1]) * k + tall / 2];      // u keeps lines and letters in proportion
        g.setTransform(dpr, 0, 0, dpr, 0, 0);
        g.lineJoin = g.lineCap = 'round';
        ground(to, k);
        const line = (pts, width, colour) => { g.beginPath(); pts.forEach((p, n) => g[n ? 'lineTo' : 'moveTo'](...to(p))); g.lineWidth = width * u; g.strokeStyle = colour; g.stroke(); };
        const dot = (p, r, fill, ring, rim) => { g.beginPath(); g.arc(...to(p), r * u, 0, 7); g.fillStyle = fill; g.fill(); g.lineWidth = rim * u; g.strokeStyle = ring; g.stroke(); };
        const all = tracks.filter(Boolean);
        all.forEach(t => line(t.pts, 6.5, 'rgba(255,246,224,.75)'));
        all.forEach(t => line(t.pts, 3.2, INK));
        const leg = tracks[move ? move.k : i];
        if (leg && i >= 0) { line(leg.pts, 11, CREAM); line(leg.pts, 6.5, RED); }
        const seen = new Set();
        tour.stops.forEach(q => { if (!seen.has(q.at)) { seen.add(q.at); dot(M.places[q.at].p, 5.5, CREAM, INK, 2.5); } });
        // The names, most important first. A name with no free room is left out until it matters.
        const names = [], here = i >= 0 && tour.stops[i].at, from = move && (move.back ? tour.stops[move.k] : { at: tour.stops[move.k].from || tour.stops[move.k - 1].at });
        if (here) names.push([M.places[here].p, M.places[here].name, 28, 1, 13]);
        if (spoken) names.push([spoken.q.p, spoken.q.name, 24, 1, 12]);
        if (from && from.at !== here) names.push([M.places[from.at].p, M.places[from.at].name, 21, 0, 8]);
        seen.forEach(id => { if (id !== here && !(from && from.at === id) && !(spoken && spoken.q.id === id)) names.push([M.places[id].p, M.places[id].name, 18, 0, 7]); });
        if (spoken) {
            const age = still.matches ? 1 : Math.min(1, (now - spoken.start) / 1500);
            if (age < 1) { g.beginPath(); g.arc(...to(spoken.q.p), (9 + 34 * age) * u, 0, 7); g.lineWidth = 4 * u; g.strokeStyle = `rgba(255,246,224,${1 - age})`; g.stroke(); }
            dot(spoken.q.p, 8, '#2f7fb5', CREAM, 3);
        }
        if (here) {
            const t = move ? ease(move.t) : 1, p = move && move.t < 1 ? leg.at(leg.length * (move.back ? 1 - t : t)) : ends[i];
            dot(p, 11, GOLD, INK, 3.5);
        }
        letter(names, [...seen].map(id => to(M.places[id].p)), to, wide, tall, u);
    }
    // The painted maps, closer ones on top once the view is near enough. Until they load, plain land and water.
    function ground(to, k) {
        const ready = f => f.img.complete && f.img.naturalWidth;
        g.fillStyle = '#d6c4a0';
        g.fillRect(0, 0, canvas.width, canvas.height);
        if (!ready(frames[0])) M.water.forEach(w => { g.beginPath(); w.ring.forEach((p, n) => g[n ? 'lineTo' : 'moveTo'](...to(p))); g.fillStyle = '#6892b4'; g.fill(); });
        frames.forEach((f, n) => {
            if (!ready(f)) return;
            const show = n ? Math.max(0, Math.min(1, (frames[0].h / view.h - 1.5) / 2)) : 1;
            if (!show || (n && (Math.abs(view.x - (f.x0 + f.x1) / 2) > f.w || Math.abs(view.y - (f.y0 + f.y1) / 2) > f.h))) return;
            g.globalAlpha = show;
            g.drawImage(f.img, ...to([f.x0, f.y1]), f.w * k, f.h * k);
            g.globalAlpha = 1;
        });
    }
    // Each name takes the first free spot beside its dot, clear of the other dots and names.
    function letter(names, dots, to, wide, tall, u) {
        const taken = dots.map(([x, y]) => [x - 6 * u, y - 6 * u, x + 6 * u, y + 6 * u]);
        for (const [p, text, size, bold, gap] of names) {
            const px = size * u, [x, y] = to(p);
            if (x < 0 || y < 0 || x > wide || y > tall) continue;
            g.font = `${bold ? 'bold ' : ''}${px}px Georgia, 'Times New Roman', serif`;
            const w = g.measureText(text).width, off = (gap + 5) * u;
            const spots = [[x + off, y], [x - off - w, y], [x - w / 2, y - off - px * 0.4], [x - w / 2, y + off + px * 0.4], [x + off * 0.7, y - off], [x + off * 0.7, y + off], [x - off * 0.7 - w, y - off], [x - off * 0.7 - w, y + off]];
            const room = spots.map(([a, b]) => [a - 2, b - px * 0.55, a + w + 2, b + px * 0.55]);
            const free = r => r[0] > 4 && r[2] < wide - 4 && r[1] > 4 && r[3] < tall - 4 && !taken.some(o => r[0] < o[2] && r[2] > o[0] && r[1] < o[3] && r[3] > o[1]);
            let n = room.findIndex(free);
            if (n < 0) { if (!bold) continue; n = room.findIndex(r => r[0] > 4 && r[2] < wide - 4); if (n < 0) n = 0; }
            taken.push(room[n], [x - gap * u, y - gap * u, x + gap * u, y + gap * u]);
            g.textBaseline = 'middle';
            g.lineWidth = px * 0.3; g.strokeStyle = 'rgba(255,246,224,.92)'; g.strokeText(text, ...spots[n]);
            g.fillStyle = INK; g.fillText(text, ...spots[n]);
        }
    }
    return { open, close, stop, travel, near, settle };
})();
