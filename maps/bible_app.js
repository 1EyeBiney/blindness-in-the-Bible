/* bible_app.js - AudioMaps: follow journeys through Bible lands by sound, or explore the places freely.
   Uses map_audio.js for sound and city_geo.js for lines and directions. */
AMAP.bibleApp = (() => {
    const C = AMAP.cityGeo, A = AMAP.audio, $ = id => document.getElementById(id), MI = 69.05;
    const st = { mode: 'none', tour: null, i: 0, here: '', p: [0, 0], step: 1, shape: -1, last: '', lastMove: 0, timer: null, waiting: [], playing: false, around: true, at: '', order: 0, hinted: false };
    let M, P;                                              // the current map, and its places in miles

    // ---------- Setting up a map ----------
    function load(map) {
        const [w, s, e, n] = map.box, kx = MI * Math.cos((s + n) / 2 * Math.PI / 180), mid = [(w + e) / 2, (s + n) / 2];
        const xy = p => [(p[0] - mid[0]) * kx, (p[1] - mid[1]) * MI], ring = r => ({ ...r, ring: r.ring.map(xy) }), line = r => ({ ...r, ...C.track(r.pts.map(xy), !!r.closed) });
        const places = Object.fromEntries(Object.entries(map.places).map(([id, q]) => [id, { ...q, id, p: xy(q.at) }]));
        const closed = q => q.closed ? { ...q, pts: [...q.pts, q.pts[0]] } : q;
        const tours = map.tours.map(t => ({ ...t, legs: t.stops.map((q, i) => i ? line({ pts: [places[q.from || t.stops[i - 1].at].at, ...(q.via || []), places[q.at].at] }) : null) }));
        return { ...map, places, tours, half: [(e - w) * kx / 2, (n - s) * MI / 2], unit: map.unit,
                 land: map.land && map.land.map(ring), seas: (map.seas || []).map(ring), water: map.water.map(ring), areas: map.areas.map(ring), rivers: map.rivers.map(line), lines: map.lines.map(q => line(closed(q))), visits: AMAP.bible.visits[map.id] || {}, shapes: map.shapes.map(q => line(closed(q))) };
    }
    const maps = AMAP.bible.maps.map(load);

    // The picture for sighted people, from bible_picture.js, if the page has one. It follows what is heard and says nothing.
    const pic = (what, ...rest) => { if (AMAP.picture) AMAP.picture[what](...rest); };

    // ---------- Words ----------
    function show(text) { st.last = text; $('readout').textContent = text; }
    function say(text, wait = 0) {
        show(text);
        $('live').textContent = '';
        clearTimeout(st.timer);
        st.timer = setTimeout(() => { $('live').textContent = text; }, 30 + wait * 1000);
    }
    function hush() { A.stop(); clearTimeout(st.timer); st.waiting.forEach(clearTimeout); st.waiting = []; st.playing = false; pic('settle'); }
    const later = (sec, fn) => st.waiting.push(setTimeout(fn, sec * 1000));
    const cap = t => t[0].toUpperCase() + t.slice(1);
    const list = a => a.length < 2 ? a.join('') : `${a.slice(0, -1).join(', ')} and ${a[a.length - 1]}`;
    const low = name => name.replace(/^The /, 'the ');
    // On the wide map, distances are rounded to ten miles, or to fifty from two hundred up.
    const rounded = mi => mi < 200 ? Math.max(1, Math.round(mi / 10)) * 10 : Math.round(mi / 50) * 50;
    function far(mi) {
        if (M.wide) return mi < 5 ? 'a few miles' : `${rounded(mi).toLocaleString('en-GB')} miles`;
        if (mi < 0.19) return `${Math.max(10, Math.round(mi * 528) * 10)} feet`;
        const n = mi < 9.5 ? mi.toFixed(1).replace(/\.0$/, '') : String(Math.round(mi));
        return `${n} mile${n === '1' ? '' : 's'}`;
    }
    const between = (a, b) => `${far(C.dist(a, b))} ${C.compass(C.bearing(a, b))}`;
    // Distances as a landmark's voice says them: whole miles, or rounded yards inside Jerusalem. Numbers are words, which the voices read best.
    const ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' ');
    const inWords = n => n < 20 ? ONES[n] : n < 100 ? 'twenty thirty forty fifty sixty seventy eighty ninety'.split(' ')[Math.floor(n / 10) - 2] + (n % 10 ? '-' + ONES[n % 10] : '') : n >= 1000 && n < 1100 ? `one thousand${n % 100 ? ' ' + inWords(n % 100) : ''}` : `${inWords(Math.floor(n / 100))} hundred${n % 100 ? ' ' + inWords(n % 100) : ''}`;
    function spokenFar(mi) {
        if (M.wide) return mi < 5 ? 'a few miles' : inWords(rounded(mi)) + ' miles';
        const yards = mi * 1760, near = yards < 175 ? Math.max(1, Math.round(yards / 50)) * 50 : Math.round(yards / 100) * 100;
        if (M.unit === 'foot' && near < 900) return near === 50 ? 'fifty yards' : inWords(near) + ' yards';
        if (M.unit === 'foot' && mi < 0.875) return mi < 0.625 ? 'half a mile' : 'three quarters of a mile';
        const n = Math.round(mi);
        return n < 1 ? 'less than a mile' : `${inWords(n)} mile${n === 1 ? '' : 's'}`;
    }
    const stepWords = () => { const n = M.steps[st.step]; return M.unit === 'foot' ? `${n} feet` : n === 0.5 ? 'half a mile' : `${n} mile${n === 1 ? '' : 's'}`; };
    const SURE = { certain: 'Location: well established.', likely: 'Location: likely, not certain.', debated: 'Location: debated.', unknown: 'Location: unknown. This is a traditional or typical spot.' };
    const height = ft => ft === undefined ? '' : ft === 0 ? ' It is at sea level.' : ` It is about ${Math.abs(ft).toLocaleString('en-GB')} feet ${ft < 0 ? 'below' : 'above'} sea level.`;

    // ---------- Geometry ----------
    function inRing(p, r) {
        let inside = false;
        for (let i = 0, j = r.length - 1; i < r.length; j = i++) {
            const a = r[i], b = r[j];
            if ((a[1] > p[1]) !== (b[1] > p[1]) && p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]) inside = !inside;
        }
        return inside;
    }
    // Some maps outline their waters. The wide map outlines its land, and the rest is sea.
    const waterAt = p => M.water.find(w => inRing(p, w.ring)) || (M.land && !M.land.some(l => inRing(p, l.ring)) ? M.seas.find(s => inRing(p, s.ring)) || { name: 'the Mediterranean Sea' } : undefined);
    const areaAt = p => (waterAt(p) || M.areas.find(a => inRing(p, a.ring)) || { name: M.elsewhere }).name;
    const ear = p => [p[0] / M.half[0], p[1] / M.half[1]].map(v => Math.max(-1, Math.min(1, v)));
    const span = pts => [0, 1].map(k => { const v = pts.map(p => p[k]); return [Math.min(...v), Math.max(...v)]; });
    // On the wide map, a journey fills the ears and stays still, so each leg starts where the last one ended.
    function tourEar(t) {
        const [[a, b], [c, d]] = span(t.legs.flatMap(l => l ? l.pts : [])), k = 0.95 / (Math.max(b - a, d - c) / 2);
        return p => [(p[0] - (a + b) / 2) * k, (p[1] - (c + d) / 2) * k];
    }
    const stopEar = p => (M.wide && st.mode === 'tour' ? tourEar(st.tour)(p).map(v => Math.max(-1, Math.min(1, v))) : ear(p));
    // Where points along a leg are heard. On the closer maps, a short hop is stretched around its own middle so its direction stays clear.
    function legEar(leg) {
        if (M.wide && st.tour) return tourEar(st.tour);
        const [[a, b], [c, d]] = span(leg.pts), size = Math.max((b - a) / M.half[0], (d - c) / M.half[1]);
        if (size >= 0.5) return ear;
        const mid = [(a + b) / 2, (c + d) / 2], centre = ear(mid).map(v => v * 0.7), k = 0.5 / (Math.max(b - a, d - c) || 1);
        return p => centre.map((v, i) => v + (p[i] - mid[i]) * k);
    }

    // ---------- Sounds ----------
    // Plays a leg from start to end. Water ripples under it, on a crossing by boat or where it fords a river.
    // On the wide map, waves and creaking timber mean a ship, and footsteps mean a road.
    function legSound(leg, back, seconds, storm) {
        pic('travel', leg, back, seconds);
        const at = legEar(leg), n = Math.max(4, Math.min(20, Math.round(seconds / 0.09))), gap = seconds / n;
        const fords = M.rivers.filter(r => !r.dry).flatMap(r => C.crossings(leg, r));
        for (let i = 0; i <= n; i++) {
            const s = leg.length * (back ? n - i : i) / n, p = leg.at(s), [x, y] = at(p);
            A.border(x, y, i * gap);
            if (M.wide) {
                if (!waterAt(p)) A.step(x, i * gap);
                else if (i % 3 === 0) A.wave(x, i * gap, i % 6 === 0);
            } else if (waterAt(p) || fords.some(f => Math.abs(f - s) <= leg.length / n / 2)) A.water(x, i * gap);
        }
        if (storm) A.storm(at(leg.at(leg.length / 2))[0], seconds);
        return { end: seconds + 0.15, at: at(leg.at(back ? 0 : leg.length)) };
    }
    // The chime of a stop, then its recorded name if there is one. Returns when the screen reader may speak.
    function arrive(q, pos, when) {
        A.junction(...pos, when);
        const d = A.name(q.name, pos[0], when + 0.5);
        return { end: when + (d ? d + 0.65 : 0.45), named: d > 0 };
    }

    // ---------- Landmarks around you ----------
    // The closest point of a line, and the stretch of it within reach, heard from north to south.
    function lineNear(l, p, reach) {
        const n = 120, pts = Array.from({ length: n + 1 }, (_, i) => l.at(l.closed && i === n ? 0 : l.length * i / n)), ds = pts.map(q => C.dist(p, q)), k = ds.indexOf(Math.min(...ds));
        let a = k, b = k;
        while (a > 0 && ds[a - 1] < reach) a--;
        while (b < n && ds[b + 1] < reach) b++;
        return { p: pts[k], d: ds[k], run: Array.from({ length: 5 }, (_, i) => pts[Math.round(a + (b - a) * i / 4)]).sort((q, r) => r[1] - q[1]) };
    }
    // What to hear from a point: up to two podcast places, up to two waters or natural places, then whatever is nearest.
    // On the wide map: one natural place, the nearest towns, then always Jerusalem, and Rome on the way there.
    function wideLandmarks(p, skip, most) {
        const all = Object.values(M.places).filter(q => q.id !== skip).map(q => ({ ...q, kind: q.kind || 'town', pod: !!M.visits[q.id], d: C.dist(p, q.p) })).sort((a, b) => a.d - b.d);
        const ends = [M.hub, st.tour && st.tour.toward], near = all.filter(q => !ends.includes(q.id));
        const out = near.filter(q => q.kind === 'nature' && q.d <= M.near).slice(0, 1);
        for (const q of near) if (out.length < most && q.kind === 'town') out.push(q);
        return [...out.sort((a, b) => a.d - b.d), ...all.filter(q => ends.includes(q.id))];
    }
    function landmarksAt(p, skip, most = 5) {
        if (M.wide) return wideLandmarks(p, skip, most - 2);
        const best = new Map(), put = q => { if (!(best.has(q.name) && best.get(q.name).d <= q.d)) best.set(q.name, q); };
        M.lines.forEach(l => put({ name: l.name, kind: 'water', dry: l.dry, ...lineNear(l, p, M.near) }));
        Object.values(M.places).filter(q => q.id !== skip && !q.quiet && C.dist(p, q.p) > 1e-6).forEach(q => put({ ...q, kind: q.kind || 'town', pod: !!M.visits[q.id], d: C.dist(p, q.p) }));
        const all = [...best.values()].sort((a, b) => a.d - b.d), reach = q => q.kind === 'town' ? M.near : M.near * 1.6, pick = test => all.filter(q => test(q) && q.d <= reach(q)).slice(0, 2);
        const out = new Set([...pick(q => q.pod), ...pick(q => q.kind !== 'town')]);
        for (const q of all) if (out.size < 3 || (out.size < most && q.d <= M.near)) out.add(q);      // always at least three
        return [...out].sort((a, b) => a.d - b.d);
    }
    // Three rising notes that end on the pitch of the place. With side, they come from ahead or behind as well.
    const podChime = (x, y, g, t, side) => [0.67, 0.83, 1].forEach((k, i) => A.tone(A.pitch(y) * k, 'triangle', 0.16, 0.35 * g, x, t + i * 0.08, side));
    // On the wide map a landmark is heard at its own spot on the still map, so a near one sounds close to the stop.
    // Those the voices call south, southeast or southwest of the stop are behind. Returns x, the side, and the height for the pitch.
    function wideSpot(q, dy) {
        const [x, y] = stopEar(q), a = x * 80 * Math.PI / 180;
        return dy < -0.383 ? [Math.sin(a), -Math.cos(a), y] : [x, undefined, y];
    }
    // Plays each landmark from its own direction all the way round, north ahead and south behind, nearer ones louder: a sound for its kind, then its recorded name.
    // Returns when it all ends.
    function playAround(near, p, t) {
        const dir = r => { const d = C.dist(p, r) || 1; return [(r[0] - p[0]) / d, (r[1] - p[1]) / d]; };
        for (const q of near) {
            later(t, () => pic('near', q, spokenPlace(q, p)));
            const [dx, dy] = dir(q.p), [x, y, up] = M.wide ? wideSpot(q.p, dy) : [dx, dy, dy], g = 1 - 0.6 * Math.min(1, q.d / M.near);
            if (q.run) {                                   // a ripple along the water, or a low hum along a valley
                q.run.map(dir).forEach(([rx, ry], i) => q.dry ? A.tone(A.pitch(ry) / 2, 'triangle', 0.14, 0.35 * g, rx, t + i * 0.13, ry)
                    : [1, 1.05].forEach(k => A.tone(A.pitch(ry) * k, 'sine', 0.2, 0.2 * g, rx, t + i * 0.13, ry)));
                t += 0.8;
            } else if (q.pod) { podChime(x, up, g, t, y); t += 0.4; }
            else if (q.kind === 'nature') { A.tone(A.pitch(up), 'sine', 0.28, 0.3 * g, x, t, y); A.tone(A.pitch(up) * 2, 'sine', 0.28, 0.12 * g, x, t, y); t += 0.32; }
            else { A.tone(A.pitch(up), 'triangle', 0.16, 0.4 * g, x, t, y); t += 0.24; }
            const loud = 0.45 + 0.55 * g, d = A.name(q.name, x, t, loud, y);
            t += d ? d + 0.12 : 0.12;
            const keys = spokenParts(q, p).map(w => clipKey(q, w));
            q.told = d > 0 && keys.every(k => A.clips[k]);         // all recorded, so nothing is left for the screen reader to add
            if (q.told) for (const k of keys) t += A.name(k, x, t, loud, y) + 0.06;
            if (d) t += 0.15;
        }
        return t;
    }
    // What follows a landmark's name, in the same voice: "five miles, north", then "episode three" for a podcast place.
    const beside = q => q.d < (M.unit === 'foot' ? 0.01 : 0.3);
    const spokenPlace = (q, p) => beside(q) ? 'right beside you' : `${spokenFar(q.d)}, ${C.compass(C.bearing(p, q.p))}`;
    // Recorded in short pieces, distance, direction and episode, which are joined as they play.
    const spokenParts = (q, p) => [...spokenPlace(q, p).split(', '), ...(q.pod && !q.brief && !M.wide ? [spokenEpisodes(q.id)] : [])];
    const spokenEpisodes = id => { const n = M.visits[id]; return `episode${n.length > 1 ? 's' : ''} ${list(n.map(inWords))}`; };
    // Sally names a stop, and on the wide map its province or island too, speaking from where the stop lies.
    const stopName = (b, map = M) => map.wide ? hereWords(b) : b.name;
    const clipKey = (q, words) => `${q.pod ? 'Tamar' : 'David'}: ${words}`, sallyKey = name => 'Sally: ' + name;
    const aroundWords = (near, p) => !near.length ? '' : `Around you: ${near.map(q =>
        `${low(q.name)}, ${spokenPlace(q, p)}${q.pod && !M.wide ? ', ' + spokenEpisodes(q.id) : ''}`).join('; ')}.`;
    const podWords = id => (M.visits[id] || []).length ? ` Podcast: ${list(M.visits[id].map(n => `episode ${n}, ${AMAP.bible.episodes[n].title}`))}.` : '';

    // ---------- Journeys ----------
    const stops = () => st.tour.stops, placeOf = i => M.places[stops()[Math.max(0, i)].at];      // -1 is before the first stop
    const storyKey = q => 'Story: ' + q.text;              // a stop's story is recorded under this name
    const partOf = i => { while (i > 0 && !stops()[i].part) i--; return i < 0 ? '' : stops()[i].part || ''; };
    function crossed(leg) {
        return [...new Set(M.rivers.filter(r => C.crossings(leg, r).length).map(r => r.name))];
    }
    function legWords(i, back) {
        const leg = st.tour.legs[back ? i + 1 : i], q = stops()[back ? i + 1 : i], a = M.places[stops()[back ? i + 1 : i - 1].at], b = placeOf(i), from = !back && q.from ? M.places[q.from] : a;
        const out = [`${q.over ? `By ${M.wide ? 'ship' : 'boat'}, a` : 'A'}bout ${far(leg.length)} ${C.compass(C.bearing(from.p, b.p))}${from !== a ? ` from ${low(from.name)}` : ''}`];
        const over = crossed(leg);
        if (over.length && !q.over) out.push(`crossing ${list(over)}`);
        const up = b.ft - from.ft;
        if (Math.abs(up) >= 500) out.push(`${up > 0 ? 'climbing' : 'going down'} about ${(Math.round(Math.abs(up) / 100) * 100).toLocaleString('en-GB')} feet`);
        return out.join(', ') + '.';
    }
    // What Sally says before the walking sounds: "Next stop, Gergesa, from Capernaum, six miles, southeast", each piece recorded separately.
    // The distance follows the route that is then heard, as W gives it.
    function nextParts(i, back) {
        const k = back ? i + 1 : i, q = stops()[k], to = placeOf(i), from = M.places[back ? q.at : q.from || stops()[k - 1].at], mi = st.tour.legs[k].length;
        return [back ? 'Back to' : 'Next stop', stopName(to), ...(q.from && !back ? [`from ${low(from.name)}`] : []),
                M.unit === 'foot' && mi * 1760 < 25 ? 'a few steps' : spokenFar(mi), C.compass(C.bearing(from.p, to.p))];
    }
    // Says it, and returns how long it takes. If any piece has no recording, the screen reader says all of it.
    function announceNext(i, back) {
        const parts = nextParts(i, back), keys = parts.map(sallyKey), words = `${parts[0]}${back ? ' ' : ', '}${parts.slice(1).join(', ')}.`;
        if (!keys.every(k => A.clips[k])) { say(words); return 0.8 + words.length * 0.065; }
        show(words);
        let t = 0;
        keys.forEach((k, n) => { t += A.name(k, 0, t) + (n ? 0.12 : 0.05); });
        return t + 0.2;
    }
    function goStop(i, jump) {
        const n = stops().length, d = i > st.i ? 1 : -1;
        if (i < 0 || i >= n) { A.finish(); return say(d > 0 ? 'End of this journey.' : 'Start of this journey.'); }
        const next = Math.abs(i - st.i) === 1 && !jump, back = d < 0;
        const leg = next && st.tour.legs[back ? i + 1 : i], q = stops()[i], b = M.places[q.at];
        const newPart = partOf(i) !== partOf(st.i);
        st.i = i; st.here = q.at;
        pic('stop', i);
        const legStop = stops()[back ? i + 1 : i] || {};     // the stop whose leg is being travelled
        // Going back past a stop that was reached from somewhere else, the line would not end here, so skip it.
        const walk = leg && !(back && stops()[i + 1].from), seconds = walk ? Math.max(0.6, Math.min(1.8, 0.6 + leg.length / M.half[1])) + (legStop.storm ? 1.5 : 0) : 0;
        // The stop is announced first, with its distance and direction. Then the walk is heard, and then the arrival.
        const wait = walk ? announceNext(i, back) : 0;
        if (walk) pic('travel', leg, back, seconds, wait);
        const go = () => {
            let when = 0, pos = stopEar(b.p);
            if (walk) ({ end: when, at: pos } = legSound(leg, back, seconds, legStop.storm));
            const sally = !!A.clips[sallyKey(stopName(b))], { end, named } = arrive(sally ? { name: sallyKey(stopName(b)) } : b, sally && !M.wide ? [0, pos[1]] : pos, when);
            const words = [`Stop ${i + 1}`];
            if (jump || newPart) words.unshift(partOf(i));
            const head = `${words.filter(Boolean).join('. ')}. ${named ? '' : stopName(b) + '. '}`, intro = walk ? legWords(i, back) + ' ' : '';
            const near = st.around ? landmarksAt(b.p, b.id) : [], pod = st.around && M.visits[b.id], rest = `${pod ? 'This is a podcast place. ' : ''}${aroundWords(near, b.p)}`;
            // The name comes first, from its recording or the screen reader. Then the recorded story if there is one, the landmarks, and the screen reader with everything else.
            if (pod) podChime(pos[0], pos[1] - 0.2, 1, end);
            const early = !named && near.length > 0;
            if (early) say(head, end);
            let t = end + (early ? 0.5 + head.length * 0.05 : pod ? 0.45 : 0.05);
            const told = A.name(storyKey(q), 0, t);
            if (told) t += told + 0.3;
            t = playAround(near, b.p, t);
            // With Sally announcing the stop, the screen reader adds only what has no recording. W gives the leg.
            const left = aroundWords(near.filter(q => !q.told), b.p);
            const speak = `${early || sally ? '' : head}${told ? '' : q.text + ' '}${sally ? left : rest}`.trim(), full = `${head}${intro}${q.text} ${rest}`.trim();
            later(t, () => { if (speak) say(speak); show(full); });
            show(full);
        };
        if (walk) later(wait, go); else go();
    }
    function goPart(d) {
        const at = stops().map((q, i) => q.part || !i ? i : -1).filter(i => i >= 0);
        if (at.length < 2) return goStop(d > 0 ? stops().length - 1 : 0, true);
        const next = d > 0 ? at.find(i => i > st.i) : at.filter(i => i < st.i).pop();
        if (next === undefined) { A.finish(); return say(d > 0 ? 'This is the last part.' : 'Start of this journey.'); }
        goStop(next, true);
    }
    function more() {
        const item = st.mode === 'look' && lookItems().find(q => q.name === st.at);
        if (item && !item.id) return say(`${item.name}, ${M.shapes.find(l => l.name === item.name).words.replace(/(, |\. (It|This) goes )clockwise from.*$/, '')}. The closest part is ${spokenPlace(item, st.p)}.`);
        const q = st.mode === 'tour' ? stops()[Math.max(0, st.i)] : null, b = item || M.places[st.here];
        if (!b) return say('No place here. Press N for what is nearby.');
        say(`${b.name}. ${q ? `Read ${q.ref}. ${q.more ? q.more + ' ' : ''}` : ''}${b.about}${height(b.ft)} ${SURE[b.sure]}${podWords(b.id)}`);
    }
    // Plays the whole journey on its own, naming each stop. Any key stops it.
    function playTour() {
        st.playing = true;
        const next = i => {
            if (i >= stops().length) { A.finish(); st.playing = false; return say('End of the journey.'); }
            st.i = i; st.here = stops()[i].at;
            pic('stop', i);
            const b = placeOf(i), leg = st.tour.legs[i], s = leg ? legSound(leg, false, Math.max(0.4, Math.min(1.2, 0.4 + leg.length / M.half[1])), stops()[i].storm) : { end: 0, at: stopEar(b.p) };
            const { end, named } = arrive(b, s.at, s.end);
            if (named) show(b.name); else later(end, () => say(b.name));
            later(end + (named ? 0.2 : 0.7 + b.name.length * 0.06), () => next(i + 1));
        };
        next(0);
    }
    function startTour(t) {
        begin('tour');
        st.tour = t; st.i = -1; st.here = t.stops[0].at;
        pic('open', M, t, -1);
        say(`${t.name}. ${t.stops.length} stops. ${t.intro} Press Right arrow to begin at ${low(placeOf(0).name)}, and again for each stop. Enter tells you more, and P plays the whole journey.`);
    }

    // ---------- Explorer locations ----------
    // You stay in one place, facing north, and the main places around you are named from their own directions.
    const ORDERS = ['Clockwise from the north', 'Nearest first', 'In alphabetical order'];
    const SIDES = ['To the north', 'To the east', 'To the south', 'To the west'], NEAR = 'First, the closer places', FAR = 'Now, the places farther away';
    const lookIntro = (map = M) => `You are ${map.hubName ? 'at ' + map.hubName : 'in ' + map.places[map.hub].name}, facing north. These are the main places around you`;
    const lookKey = words => 'Explorer: ' + words;
    // The places in the chosen order. A lake or valley counts from its closest point, and is heard along its whole length.
    function lookItems() {
        const p = M.places[M.hub].p, item = (id, far) => {
            const q = M.places[id], l = q ? null : M.lines.find(r => r.name === id);
            const out = q ? { ...q, kind: q.kind || 'town', pod: !!M.visits[id], d: C.dist(p, q.p) } : { name: l.name, kind: 'water', dry: l.dry, ...lineNear(l, p, Infinity) };
            return { ...out, far, brief: true, deg: C.bearing(p, out.p) };
        };
        const all = [...M.look.near.map(id => item(id, false)), ...M.look.far.map(id => item(id, true))], bare = q => q.name.replace(/^The /, '');
        return all.sort([(a, b) => a.far - b.far || a.deg - b.deg, (a, b) => a.d - b.d, (a, b) => bare(a).localeCompare(bare(b))][st.order]);
    }
    // One place: its sound, name, distance and direction. Returns when it ends.
    function lookOne(q) {
        const words = `${q.name}, ${spokenPlace(q, st.p)}.`, end = playAround([q], st.p, 0);
        st.at = q.name;
        if (q.told) { show(words); return end; }
        say(words, end);
        return end + 0.8 + words.length * 0.065;
    }
    // Plays phrases and places one after another. Any key stops it, and R then repeats the place that was playing.
    function lookPlay(parts, done) {
        if (!parts.length) return done && done();
        const [q, ...rest] = parts;
        let t;
        if (typeof q === 'string') {
            t = A.name(lookKey(q), 0, 0);
            if (t) show(q + '.'); else { say(q + '.'); t = 0.8 + q.length * 0.065; }
        } else t = lookOne(q);
        later(t + 0.35, () => lookPlay(rest, done));
    }
    function lookAll(first = []) {
        const all = lookItems(), rings = st.order ? all : [NEAR, ...all.filter(q => !q.far), FAR, ...all.filter(q => q.far)];
        st.at = '';
        lookPlay([...first, ORDERS[st.order], ...rings], () => {
            if (st.hinted) return A.finish();
            st.hinted = true;
            say('That is all of them. Arrow keys play the places in one direction. S goes through them one at a time, and R repeats one. C changes the order, and P plays them all again. Enter tells you about a place.');
        });
    }
    function lookSide(deg) {
        const k = deg / 90, found = lookItems().filter(q => Math.round(q.deg / 90) % 4 === k).sort((a, b) => a.d - b.d);
        if (!found.length) { A.finish(); return say(`Nothing marked ${SIDES[k].toLowerCase()}.`); }
        lookPlay([SIDES[k], ...found]);
    }
    function lookStep(d) {
        const all = lookItems(), at = all.findIndex(q => q.name === st.at);
        lookPlay([all[at < 0 ? (d > 0 ? 0 : all.length - 1) : C.mod(at + d, all.length)]]);
    }
    function lookAgain() {
        const q = lookItems().find(r => r.name === st.at);
        if (q) lookPlay([q]); else say(st.last);
    }
    function look() {
        if (!M.look) return say(`Explorer locations are on these maps: ${list(maps.filter(m => m.look).map(m => m.name))}.`);
        begin('look');
        Object.assign(st, { here: M.hub, p: M.places[M.hub].p, at: '' });
        lookAll([lookIntro()]);
    }

    // ---------- Exploring ----------
    // "Nazareth, in Galilee", but "Golgotha, outside the wall" and "Bethphage, on the Mount of Olives".
    const inArea = area => /^(outside|just|east|beyond)/.test(area) ? area : `${/^the foot/.test(area) ? 'at' : /mount$|^the Mount|^the coast|^the island/.test(area) ? 'on' : 'in'} ${area}`;
    const hereWords = b => low(b.name) === b.area || b.name.endsWith(' in ' + b.area) || b.name === b.area ? b.name : `${b.name}, ${inArea(b.area)}`;
    function visit(id, from) {
        const b = M.places[id], start = from ? ear(from) : [0, 0], pos = ear(b.p);
        st.here = id; st.p = b.p;
        A.spot(...pos, ...start);
        const d = A.name(b.name, pos[0], 0.8), words = `${hereWords(b)}.`;
        say(`${d ? cap(words.slice(b.name.length + 2) || 'here.') : words}${from && C.dist(from, b.p) > 1e-6 ? ` ${cap(between(from, b.p))}.` : ''}`, d ? d + 0.9 : 0);
    }
    function toward(deg) {
        const best = Object.values(M.places).filter(q => q.id !== st.here && C.dist(st.p, q.p) > 1e-6).map(q => {
            const off = Math.abs(C.turn(deg, C.bearing(st.p, q.p)));
            return { q, off, score: C.dist(st.p, q.p) * (1 + off / 45) };
        }).filter(q => q.off <= 60).sort((a, b) => a.score - b.score)[0];
        if (!best) { A.finish(); return say(`Nothing farther ${C.compass(deg)}.`); }
        visit(best.q.id, st.p);
    }
    function byName(d) {
        const ids = Object.values(M.places).sort((a, b) => a.name.replace(/^The /, '').localeCompare(b.name.replace(/^The /, ''))).map(q => q.id), at = ids.indexOf(st.here);
        visit(ids[at < 0 ? 0 : C.mod(at + d, ids.length)], st.p);
    }
    function roam(dx, dy) {
        const n = M.steps[st.step] / (M.unit === 'foot' ? 5280 : 1), from = st.p, p = [from[0] + dx * n, from[1] + dy * n];
        if (Math.abs(p[0]) > M.half[0] || Math.abs(p[1]) > M.half[1]) { A.finish(); return say('Edge of the map.'); }
        const was = areaAt(from), now = areaAt(p), wet = waterAt(p), out = [];
        const ford = M.rivers.filter(r => C.crossings(C.track([from, p]), r).length && !wet && !waterAt(from));
        st.p = p;
        if (wet || ford.some(r => !r.dry)) A.water(ear(p)[0]);
        A.inside(...ear(p));
        if (was !== now) { A.cross(dx); out.push(cap(now)); }
        if (ford.length) out.push(`Crossed ${list(ford.map(r => r.name))}`);
        const close = Object.values(M.places).map(q => [C.dist(q.p, p), q]).sort((a, b) => a[0] - b[0])[0];
        const hit = close[0] <= n * 0.71 ? close[1] : null;
        if (hit && hit.id !== st.here) {
            const pos = ear(hit.p);
            A.junction(...pos, 0.15);
            const d = A.name(hit.name, pos[0], 0.65);
            out.push(`${d ? 'It is' : `${hit.name},`} ${close[0] < n * 0.1 ? 'right here' : between(p, hit.p)}`);
            st.here = hit.id;
            return say(out.join('. ') + '.', d ? d + 0.8 : 0);
        }
        st.here = hit ? hit.id : '';
        if (out.length) say(out.join('. ') + '.');
    }
    function nearby() {
        const p = st.mode === 'tour' ? M.places[st.here].p : st.p, near = landmarksAt(p, st.here, 6);
        if (!near.length) return say(`Nothing marked within ${M.near} miles.`);
        const end = playAround(near, p, 0), left = aroundWords(near.filter(q => !q.told), p);
        if (left) say(left, end);
        show(aroundWords(near, p));
    }
    // Plays the shape of a coast, lake, river or wall, scaled to fill the ears.
    function shapes(d) {
        st.shape = st.shape < 0 ? (d > 0 ? 0 : M.shapes.length - 1) : C.mod(st.shape + d, M.shapes.length);
        const l = M.shapes[st.shape], [[a, b], [c, e]] = span(l.pts), half = Math.max(b - a, e - c) / 2, mid = [(a + b) / 2, (c + e) / 2];
        const text = `${l.name}, ${l.words}.`, wait = 1 + text.length * 0.065;
        say(text);
        later(wait, () => {
            for (let i = 0; i <= 50; i++) { const p = l.at(l.closed && i === 50 ? 0 : l.length * i / 50); A.border((p[0] - mid[0]) / half, (p[1] - mid[1]) / half, i * 0.1); }
            A.tone(100, 'triangle', 0.2, 0.4, 0, 5.3);
        });
    }
    function explore(id, words = '') {
        begin('explore');
        st.here = id; st.p = M.places[id].p;
        A.spot(...ear(st.p));
        say(`${words}${hereWords(M.places[id])}. Arrow keys go to the next place in that direction. Enter tells you about it.`);
    }
    function toggleRoam() {
        if (st.mode === 'roam') {
            const id = Object.values(M.places).sort((a, b) => C.dist(a.p, st.p) - C.dist(b.p, st.p))[0].id;
            st.mode = 'explore';
            return visit(id, st.p);
        }
        st.mode = 'roam';
        say(`Roam mode. Arrow keys move ${stepWords()}. You are in ${areaAt(st.p)}. M goes back to moving between places.`);
    }
    // Between Paul's wide map and the closer map of the land, at a place on both. Going back returns to the journey.
    function swap() {
        const id = st.here, back = st.back, to = back && back.tour ? back.map : maps.findIndex(m => !m.wide !== !M.wide && m.places[id]), now = { map: maps.indexOf(M), tour: st.tour, i: st.i };
        if (to < 0) return say(`Only a place on both maps, such as Jerusalem or Damascus, can switch between ${low(maps[0].name)} and Paul's world.`);
        $('map-choice').value = to;
        chooseMap(to);
        whenReady(() => arriveOn(id, back, now));
    }
    function arriveOn(id, back, now) {
        st.back = back && back.tour ? null : now;
        if (back && back.tour) {
            Object.assign(st, { mode: 'tour', tour: back.tour, i: back.i });
            $('journey').value = M.tours.indexOf(back.tour);
            writeStops();
            st.here = placeOf(st.i).id;
            pic('open', M, st.tour, st.i);
            return say(`${M.name}. ${stopName(M.places[st.here])}. Back on your journey, ${st.tour.name}.`);
        }
        explore(id, `${M.name}. `);
    }
    function setStep(d) {
        st.step = Math.max(0, Math.min(M.steps.length - 1, st.step + d));
        say(`Step size ${stepWords()}.`);
    }

    // ---------- Keys ----------
    function where() {
        const hub = M.places[M.hub];
        const off = p => C.dist(p, hub.p) < 0.01 ? '' : ` ${cap(between(hub.p, p))} of ${M.hubName || low(hub.name)}.`;
        if (st.mode === 'tour') { const b = placeOf(st.i); if (st.i < 0) return say(`Before the first stop, ${b.name}. Press Right arrow to begin.`); return say(`${hereWords(b)}. Stop ${st.i + 1} of ${stops().length} on this journey, ${st.tour.name}${partOf(st.i) ? `, in the part called ${partOf(st.i)}` : ''}.${off(b.p)}${st.i ? ` From the stop before: ${legWords(st.i, false)}` : ''}`); }
        if (st.mode === 'look') return say(`${lookIntro().split('.')[0]}.${st.at ? ` The last place you heard was ${low(st.at)}.` : ''}`);
        if (st.mode === 'explore') { A.spot(...ear(st.p)); return say(`${hereWords(M.places[st.here])}.${off(st.p)}`); }
        say(`${cap(areaAt(st.p))}.${off(st.p)}`);
    }
    const HELP = {
        look: 'Explorer locations. You stay in one place, facing north, and hear what is around you. Up, Right, Down and Left arrows play the places to the north, east, south and west, nearest first. S and Shift S go through the places one at a time. R repeats the last place. C changes the order: clockwise, nearest first, or alphabetical. P plays them all. Enter tells you about the last place. E explores freely from the last place. T goes back to your journey.',
        tour: 'Following a journey. Right and Left arrows go to the next or previous stop. The stop is announced with its distance and direction before you hear the walk. Down and Up jump to the next or previous part. Enter tells you more about this stop, with the Bible passage and how sure the location is. L turns the landmarks at each stop on or off. P plays the whole journey, without stories or landmarks. E leaves the journey and explores from here.',
        explore: 'Exploring. Arrow keys go to the next place north, south, east or west. S and Shift S go through the places by name. Enter tells you about this place. M switches to roaming in steps over land and water. T goes back to your journey.',
        roam: 'Roaming. Arrow keys move in steps over land and water. Minus and Equals change the step size. Enter tells you about a place when you are at one. M goes back to moving from place to place. T goes back to your journey.',
    };
    const COMMON = ' X starts Explorer locations, the main places around Jerusalem or the temple. N, what is nearby. O and Shift O play the shapes of the map, such as a lake or a wall. G switches between the wide map of Paul\'s world and the closer map, at a place on both. W, where am I. R repeats. H switches HRTF. Control Shift F reports a problem. Escape leaves the map.';
    function backToTour() {
        if (!st.tour) return say('You have not started a journey on this map.');
        begin('tour');
        st.here = placeOf(st.i).id;
        pic('open', M, st.tour, st.i);
        where();
    }
    const ACTIONS = () => ({
        '?': () => say(HELP[st.mode] + COMMON), w: where, g: swap, x: look, n: nearby, r: () => st.mode === 'look' ? lookAgain() : say(st.last), enter: more,
        o: e => shapes(e && e.shiftKey ? -1 : 1), escape: () => $('map-choice').focus(),
        h: () => { A.hrtf = !A.hrtf; say(A.hrtf ? 'HRTF on. Use headphones.' : 'HRTF off. Plain stereo.'); },
        ...(st.mode === 'tour' ? { p: playTour, l: () => { st.around = !st.around; say(st.around ? 'Landmarks at each stop are on.' : 'Landmarks at each stop are off. N still plays them.'); }, e: () => explore(st.here, 'Exploring freely. ') } : st.mode === 'look' ? {
            p: () => lookAll(), s: e => lookStep(e.shiftKey ? -1 : 1), c: () => { st.order = (st.order + 1) % ORDERS.length; lookAll(); },
            e: () => explore((lookItems().find(q => q.name === st.at) || {}).id || M.hub, 'Exploring freely. '), t: backToTour,
        } : {
            s: e => { st.mode = 'explore'; byName(e.shiftKey ? -1 : 1); }, m: toggleRoam,
            t: backToTour,
            ...(st.mode === 'roam' && { '-': () => setStep(-1), '=': () => setStep(1), '+': () => setStep(1) }),
        }),
    });
    const ARROWS = { ArrowUp: [0, 1, 0], ArrowDown: [0, -1, 180], ArrowLeft: [-1, 0, 270], ArrowRight: [1, 0, 90] };
    function onKey(e) {
        if (e.ctrlKey || e.altKey || e.metaKey || st.mode === 'none') return;
        const arrow = ARROWS[e.key];
        if (arrow) {
            e.preventDefault();
            const now = performance.now();
            if (e.repeat && (st.mode !== 'roam' || now - st.lastMove < 150)) return;
            st.lastMove = now;
            hush();
            if (st.mode === 'look') return lookSide(arrow[2]);
            if (st.mode === 'tour') return arrow[0] ? goStop(st.i + arrow[0]) : goPart(-arrow[1]);
            return st.mode === 'roam' ? roam(arrow[0], arrow[1]) : toward(arrow[2]);
        }
        const act = ACTIONS()[e.key.toLowerCase()];
        if (!act) return;
        e.preventDefault();
        if (e.repeat) return;
        hush();
        act(e);
    }

    // ---------- The page ----------
    // The present-day map, from middle_east_app.js, comes last in the Map box. It has its own keys, and its tours fill the Journey box.
    const T = AMAP.extra, today = () => !!T && +$('map-choice').value === maps.length;
    // In Explorer locations, each name is also shown in large type, for low vision.
    function begin(mode) { A.init(); hush(); st.mode = mode; pic('close'); $('readout').className = mode === 'look' ? 'large' : ''; }
    function chooseMap(i) {
        hush();
        pic('close');
        $('readout').className = '';
        $('look').hidden = i === maps.length || !maps[i].look;
        if (T) {
            const on = i === maps.length;
            T.use(on);
            ['today-help', 'country-box'].forEach(id => { $(id).hidden = !on; });
            $('bible-help').hidden = on;
            $('map').setAttribute('aria-label', on ? 'Map of the Middle East today' : 'Bible lands map');
            if (on) {
                Object.assign(st, { mode: 'none', tour: null });
                $('journey').replaceChildren(...T.tours.map((t, k) => new Option(`${t.name}, ${t.stops.length} stops`, k)));
                writeStops();
                return show('Choose Follow this journey, or Explore freely.');
            }
        }
        M = maps[i]; P = M.places;
        Object.assign(st, { mode: 'none', tour: null, i: 0, step: M.step, shape: -1, at: '', here: M.start, p: P[M.start].p });
        $('journey').replaceChildren(...M.tours.map((t, k) => new Option(`${t.name}, ${t.stops.length} stops`, k)));
        writeStops();
        show('Choose Follow this journey, or Explore freely.');
    }
    // The same journey as ordinary text, for reading without the map.
    function writeStops() {
        if (today()) return $('stops').replaceChildren(...T.tourText(+$('journey').value), ...T.countriesText());
        const t = M.tours[$('journey').value], out = [], el = (tag, text) => Object.assign(document.createElement(tag), { textContent: text });
        let ol = null;
        out.push(el('p', t.intro));
        t.stops.forEach((q, i) => {
            const b = P[q.at];
            if (q.part) out.push(el('h3', q.part));
            if (!ol || q.part) { ol = el('ol', ''); ol.start = i + 1; out.push(ol); }
            ol.append(el('li', `${b.name}. ${q.text} (${q.ref}.) ${q.more ? q.more + ' ' : ''}${SURE[b.sure]}`));
        });
        const pods = Object.entries(M.visits).flatMap(([id, ns]) => ns.map(n => [n, id])).sort((x, y) => x[0] - y[0]);
        out.push(el('h3', 'Podcast places on this map'));
        const ul = el('ul', '');
        pods.forEach(([n, id]) => { const e = AMAP.bible.episodes[n], li = el('li', `${P[id].name}: `); li.append(Object.assign(el('a', `episode ${n}, ${e.title}`), { href: e.url })); ul.append(li); });
        out.push(ul);
        $('stops').replaceChildren(...out);
    }

    // ---------- Opening a map ----------
    // Each map's recordings are fetched when it is first opened. If they can't be, the screen reader says everything.
    const fetched = {};
    function fetchVoice(file) {
        return fetched[file] = fetched[file] || new Promise(done => {
            const s = document.createElement('script');
            s.src = file;
            s.onload = () => done(true);
            s.onerror = () => { s.remove(); delete fetched[file]; done(false); };        // tried again next time
            document.head.append(s);
        });
    }
    const voiceFiles = () => today() ? ['voice_middle_east.js'] : ['voice_bible_shared.js', `voice_bible_${M.id}.js`];
    const WELCOME = 'Welcome. Please use headphones. On any map, question mark tells you the keys, R repeats, and Control Shift F reports a problem. Press Enter to begin.';
    let gate = null;                                       // set while a map is waiting to open
    const visited = () => { try { return localStorage.getItem('audiomaps_visited'); } catch (err) { return true; } };
    // Puts focus on the map, gets its recordings, then starts. The very first time, a welcome comes first and waits for Enter.
    function whenReady(start) {
        A.init();
        hush();
        const me = gate = { greet: !visited(), loaded: false };
        me.go = () => {
            if (gate !== me || !me.loaded || me.greet) return;
            gate = null;
            if (!me.failed) return start();
            say('The recorded voices could not be loaded, so your screen reader will say everything.');
            later(6, start);
        };
        $('map').focus();
        if (me.greet) say(WELCOME);
        else later(0.4, () => { if (gate === me) say('Loading the recorded voices.'); });
        Promise.all(voiceFiles().map(fetchVoice)).then(async ok => {
            await A.loadVoice();
            me.failed = ok.includes(false);
            me.loaded = true;
            if (gate === me && !me.greet) hush();          // drops the loading message if it has not been said yet
            me.go();
        });
    }
    // While a map is waiting to open, its keys do nothing else.
    function atGate(e) {
        if (!gate || e.ctrlKey || e.altKey || e.metaKey || e.key === 'Tab' || e.key === 'Shift') return;
        e.preventDefault();
        e.stopImmediatePropagation();
        if (e.repeat) return;
        if (e.key === 'Escape') { shut(); return $('map-choice').focus(); }
        if (e.key === 'Enter' && gate.greet) {
            try { localStorage.setItem('audiomaps_visited', '1'); } catch (err) { /* the welcome plays again next time */ }
            gate.greet = false;
            if (gate.loaded) return gate.go();
        }
        say(gate.greet ? WELCOME : 'Still loading the recorded voices.');
    }
    function shut() { gate = null; hush(); }
    const inTour = (fn, key) => () => { if (today()) return T.controls.touring() ? T.controls[key]() : AMAP.app.say('Press Follow this journey first.'); if (st.mode !== 'tour') return say('Press Follow this journey first.'); hush(); fn(); };
    $('map-choice').replaceChildren(...maps.map((m, i) => new Option(m.name, i)), ...(T ? [new Option('The Middle East today', maps.length)] : []));
    if (T) { T.own.exit = 'map-choice'; T.own.onTour = k => { $('journey').value = k; writeStops(); }; }
    $('map-choice').addEventListener('change', e => { shut(); st.back = null; chooseMap(+e.target.value); });
    $('journey').addEventListener('change', () => { shut(); pic('close'); if (today()) T.use(true); st.mode = 'none'; st.tour = null; writeStops(); show('Press Follow this journey to start.'); });
    // Focus moves first, so the screen reader announces the map and then what is said.
    $('follow').addEventListener('click', () => whenReady(() => today() ? T.controls.start(+$('journey').value) : startTour(M.tours[$('journey').value])));
    $('look').addEventListener('click', () => whenReady(look));
    $('explore').addEventListener('click', () => whenReady(() => today() ? $('open').click() : explore(M.start, `${M.name}. `)));
    $('prev').addEventListener('click', inTour(() => goStop(st.i - 1), 'previous'));
    $('next').addEventListener('click', inTour(() => goStop(st.i + 1), 'next'));
    $('more').addEventListener('click', inTour(more, 'more'));
    $('play').addEventListener('click', inTour(playTour, 'play'));
    $('stop').addEventListener('click', () => { shut(); if (T) T.controls.stop(); });
    $('map').addEventListener('keydown', atGate, true);
    $('map').addEventListener('keydown', onKey);
    chooseMap(0);
    return { st, maps, areaAt, waterAt, crossed, landmarksAt, legEar, storyKey, sallyKey, stopName, nextParts, lookItems, lookKey, lookIntro, lookPhrases: [...ORDERS, ...SIDES, NEAR, FAR], clipKey, spokenParts, get map() { return M; } };
})();
