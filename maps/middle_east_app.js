/* middle_east_app.js - AudioMaps: adds cities, landmarks, rivers, bearings and tours to the country map.
   map_app.js still does the countries and their borders. It calls AMAP.extra, at the bottom, for the rest. */
AMAP.extra = (() => {
    const App = AMAP.app, G = AMAP.geo, A = AMAP.audio, R = AMAP.region, T = AMAP.cityGeo, $ = id => document.getElementById(id);
    const { st, say, hush, later, list, cap, nameOf } = App, C = App.country, D = C.map, names = D.regions.map(r => r.name), MI = 69.05;
    D.clip = 'Today: ';                              // this map's recordings, in voice_middle_east.js, are kept under names that start with this
    const own = { heard: [], lead: '', active: true, exit: 'state', mode: null, here: null, city: -1, cityOf: -1, line: -1, tour: -1, stop: -1, on: false };      // mode: null (map_app.js is in charge), 'places' or 'tour'
    const low = n => n.replace(/^The /, 'the ');
    const ear = xy => App.countryEar(xy).map(v => Math.max(-1, Math.min(1, v)));
    const idOf = name => names.indexOf(name), toLL = p => { const o = C.toXY([0, 0]), u = C.toXY([1, 1]); return [(p[0] - o[0]) / (u[0] - o[0]), (p[1] - o[1]) / (u[1] - o[1])]; };

    // ---------- Places ----------
    const countryPlace = i => ({ name: names[i], kind: 'country', i, ll: C.shapes[i].toLL(C.shapes[i].center), p: C.spots[i] });
    const cities = D.cities.map(q => ({ name: q.name, kind: 'city', i: idOf(q.country), capital: q.capital, ll: q.at, p: C.toXY(q.at), about: R.cities[q.name] }));
    const marks = R.landmarks.map(q => ({ ...q, i: G.regionAt(C.shapes, q.at), ll: q.at, p: C.toXY(q.at) }));
    const places = [...cities, ...marks];
    const find = name => places.find(q => q.name === name) || (idOf(name) >= 0 ? countryPlace(idOf(name)) : null);
    const whereIs = q => q.kind === 'country' ? '' : q.of || (q.kind === 'city' ? `in ${low(names[q.i])}` : '');
    const title = q => `${q.name}${q.capital ? `, capital of ${low(names[q.i])}` : whereIs(q) ? `, ${whereIs(q)}` : ''}`;
    let home = find(R.home);

    // ---------- Distance and direction ----------
    // Measured at the latitude between the two places, since the map is too tall for one flat scale.
    const flat = (a, b) => [(b[0] - a[0]) * MI * Math.cos((a[1] + b[1]) / 2 * Math.PI / 180), (b[1] - a[1]) * MI];
    const dist = (a, b) => Math.hypot(...flat(a, b)), bearing = (a, b) => G.bearing([0, 0], flat(a, b));
    // Rounded to ten miles from twenty up, and to fifty from two hundred up.
    const rounded = mi => mi < 19.5 ? Math.max(1, Math.round(mi)) : mi < 195 ? Math.round(mi / 10) * 10 : Math.round(mi / 50) * 50;
    const far = mi => `${rounded(mi).toLocaleString('en-US')} mile${rounded(mi) === 1 ? '' : 's'}`;
    const from = (a, b) => `${far(dist(a.ll, b.ll))} ${G.compass(bearing(a.ll, b.ll))} of ${a.kind === 'country' ? 'the middle of ' : ''}${low(a.name)}`;
    const touching = (i, j) => C.around[i].list.some(n => n.id === j);

    // ---------- Recorded words ----------
    const ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' ');
    const inWords = n => n < 20 ? ONES[n] : n < 100 ? 'twenty thirty forty fifty sixty seventy eighty ninety'.split(' ')[Math.floor(n / 10) - 2] + (n % 10 ? '-' + ONES[n % 10] : '')
        : n % 1000 < 100 && n >= 1000 ? `${ONES[Math.floor(n / 1000)]} thousand${n % 1000 ? ' ' + inWords(n % 1000) : ''}` : `${inWords(Math.floor(n / 100))} hundred${n % 100 ? ' ' + inWords(n % 100) : ''}`;
    const milesClip = n => `${inWords(n)} mile${n === 1 ? '' : 's'}`;
    const spoken = (a, b) => [milesClip(rounded(dist(a.ll, b.ll))), G.compass(bearing(a.ll, b.ll))];             // such as "four hundred miles", "east"
    const PHRASES = { share: 'They share a border', apart: 'They do not touch', capital: 'the capital', fromHome: 'from your home point', isHome: 'your home point', newHome: 'Your home point is now',
        around: 'all around', most: 'on most sides', fromSyria: 'from Syria' };
    const ready = parts => parts.length > 0 && parts.every(w => A.clips[D.clip + w]);
    // Plays recorded pieces one after another. Returns when they end.
    function play(parts, x, when, y, gain = 1) { for (const w of parts) when += A.name(D.clip + w, x, when, gain, y) + 0.08; return when; }
    // Says something with the recordings if every piece has one, and leaves "rest" to the screen reader. Without them, the screen reader says it all.
    function voiced(parts, x, when, full, rest = '') {
        if (!ready(parts)) return say(full);
        const end = play(parts, x, when);
        say('', full);
        if (rest) later(end + 0.1, () => say(rest, full));
    }

    // Where you are now, in any mode.
    function here() {
        if (own.mode) return own.here;
        if (st.mode === 'country') return countryPlace(st.home);
        const ll = st.shape.toLL(App.xy()), i = st.mode === 'roam' ? st.here : st.home;
        return { name: st.mode === 'roam' ? 'this spot' : `this spot on the border of ${low(names[i])}`, spot: true, i, ll, p: C.toXY(ll) };
    }

    // ---------- Countries ----------
    const wraps = n => n.pull < 0.3 && n.id < -1;                      // the sea around an island
    function neighborWords(i) {
        const near = C.around[i].list, land = near.filter(n => !wraps(n)), sea = near.filter(wraps);
        const text = land.map(n => `${low(nameOf(n.id))}, ${G.compass(n.dir)}`).join('; ');
        return `${text ? `Around ${low(names[i])}, clockwise from the north: ${text}.` : `${names[i]} has no land neighbors.`}${sea.length ? ` ${cap(nameOf(sea[0].id))} is ${land.length ? 'on most sides' : 'all around'}.` : ''}`;
    }
    function surroundings(i) {
        const near = C.around[i].list, sea = near.find(wraps), land = near.filter(n => !wraps(n)), parts = n => [cap(nameOf(n.id)), wraps(n) ? land.length ? PHRASES.most : PHRASES.around : G.compass(n.dir)];
        if (ready(near.flatMap(parts))) {
            let t = 0;
            for (const n of land) { const a = n.dir * Math.PI / 180, x = Math.sin(a), y = Math.cos(a); A.tone(A.pitch(y), 'triangle', 0.2, 0.35, x, t, y); t = play(parts(n), x, t + 0.22, y) + 0.15; }
            if (sea) { A.wave(0, t); play(parts(sea), 0, t + 0.3); }
            return say('', neighborWords(i));
        }
        land.forEach((n, k) => { const a = n.dir * Math.PI / 180; A.tone(A.pitch(Math.cos(a)), 'triangle', 0.2, 0.35, Math.sin(a), k * 0.22, Math.cos(a)); });
        say(neighborWords(i));
    }
    function showCountry(i, was) {
        const lead = own.lead, fresh = was === null || was === i, a = fresh ? null : countryPlace(was), x = ear(C.spots[i])[0];
        own.lead = '';
        voiced([names[i], ...(a ? [G.compass(bearing(a.ll, countryPlace(i).ll)), touching(was, i) ? PHRASES.share : PHRASES.apart] : [])], x, 0.6, lead + countryWords(i, was), fresh ? `${lead}${cap(App.region(i))}.` : '');
    }
    function countryWords(i, was) {
        if (was === null || was === i) return `${names[i]}, ${App.region(i)}.`;
        const a = countryPlace(was), b = countryPlace(i);
        return `${names[i]}, ${G.compass(bearing(a.ll, b.ll))} of ${low(a.name)}. ${touching(was, i) ? 'They share a border.' : 'They do not touch.'}`;
    }
    const citiesOf = i => cities.filter(q => q.i === i);
    const countryAbout = i => { const [capital, size, about] = R.countries[names[i]]; return `${capital ? `Capital: ${capital}. ` : ''}${cap(size)}. ${about}`; };

    // ---------- Cities, landmarks and lines ----------
    function goTo(q, was, words = '') {
        const [x, y] = ear(q.p);
        own.here = q;
        if (q.i >= 0) { st.home = q.i; $('state').value = q.i; }
        A.spot(x, y, ...(was ? ear(was.p) : [0, 0]));
        if (q.kind === 'sea') A.wave(x, 0.25); else if (q.kind === 'nature') A.tone(A.pitch(y) * 2, 'sine', 0.4, 0.12, x, 0.18);
        const moved = was && !was.spot && was !== q && dist(was.ll, q.ll) > 0.5;
        voiced([q.name, ...(q.kind === 'city' ? [names[q.i]] : []), ...(moved ? spoken(was, q) : [])], x, 0.7, `${words}${title(q)}.${moved ? ` ${cap(from(was, q))}.` : ''}`, moved ? '' : words.trim());
    }
    function nextCity(d) {
        const i = here().i;
        if (!(i >= 0)) return say('You are over the sea. Move to a country first.');
        const all = citiesOf(i);
        own.city = own.cityOf === i ? G.mod(own.city + d, all.length) : d > 0 ? 0 : all.length - 1;
        own.cityOf = i;
        const q = all[own.city], first = all[0];
        A.spot(...ear(q.p), ...ear(C.spots[i]));
        const text = (`${q.name}, ${own.city + 1} of ${all.length}${q.capital ? ', the capital' : ''}. ${own.city ? `${cap(from(first, q))}.` : `In the ${part(q, i)} of ${low(names[i])}.`}`);
        voiced([q.name, ...(q.capital ? [PHRASES.capital] : []), ...(own.city ? spoken(first, q) : [])], ear(q.p)[0], 0.7, text, own.city ? '' : `${own.city + 1} of ${all.length}. In the ${part(q, i)} of ${low(names[i])}.`);
        if (own.mode === 'places') own.here = q;
    }
    function part(q, i) {
        const sh = C.shapes[i], [x, y] = sh.toXY(q.ll), v = y / (sh.height / 2), h = x / (sh.width / 2);
        return ((v > 1 / 3 ? 'north' : v < -1 / 3 ? 'south' : '') + (h > 1 / 3 ? 'east' : h < -1 / 3 ? 'west' : '')) || 'middle';
    }
    function toward(deg) {
        const was = own.here, best = places.filter(q => q !== was && dist(was.ll, q.ll) > 0.5).map(q => { const off = Math.abs(G.turn(deg, bearing(was.ll, q.ll))); return { q, off, score: dist(was.ll, q.ll) * (1 + off / 45) }; })
            .filter(c => c.off <= 60).sort((a, b) => a.score - b.score)[0];
        if (!best) { A.finish(); return say(`Nothing farther ${G.compass(deg)}.`); }
        goTo(best.q, was);
    }
    const byName = places.slice().sort((a, b) => a.name.replace(/^The /, '').localeCompare(b.name.replace(/^The /, '')));
    function nearby() {
        const at = here(), near = places.filter(q => dist(at.ll, q.ll) > 0.5).map(q => ({ q, d: dist(at.ll, q.ll) })).sort((a, b) => a.d - b.d).slice(0, 6);
        const text = `Near ${low(at.name)}: ${near.map(({ q, d }) => `${low(q.name)}, ${far(d)} ${G.compass(bearing(at.ll, q.ll))}`).join('; ')}.`;
        if (ready(near.flatMap(({ q }) => [q.name, ...spoken(at, q)]))) {
            let t = 0;
            for (const { q, d } of near) { const a = bearing(at.ll, q.ll) * Math.PI / 180, x = Math.sin(a), y = Math.cos(a), g = 1 - 0.5 * Math.min(1, d / 300); A.tone(A.pitch(y), 'triangle', 0.2, 0.4 * g, x, t, y); t = play([q.name, ...spoken(at, q)], x, t + 0.22, y, g) + 0.15; }
            return say('', text);
        }
        near.forEach(({ q, d }, k) => { const a = bearing(at.ll, q.ll) * Math.PI / 180; A.tone(A.pitch(Math.cos(a)), 'triangle', 0.2, 0.4 - 0.2 * Math.min(1, d / 300), Math.sin(a), k * 0.24, Math.cos(a)); });
        say(text);
    }
    const lines = R.lines.map(l => ({ ...l, ...T.track((l.river ? D.rivers.find(r => r.name === l.name) : l).pts.map(C.toXY)) }));
    // A short line is stretched around its own middle, so that its shape stays clear.
    function lineEar(pts) {
        const span = [0, 1].map(k => { const v = pts.map(p => p[k]); return [Math.min(...v), Math.max(...v)]; }), w = span[0][1] - span[0][0], h = span[1][1] - span[1][0];
        if (Math.max(w / C.width, h / C.height) * 2 >= 0.6) return ear;
        const mid = span.map(([a, b]) => (a + b) / 2), c = ear(mid).map(v => v * 0.7), k = 0.6 / (Math.max(w, h) || 1);
        return p => c.map((v, i) => v + (p[i] - mid[i]) * k);
    }
    // Plays a line from start to end: ripples for a river, waves over the sea, plain notes over land, and a chime on entering each new country.
    function playLine(l, seconds, when, wet, at = lineEar(l.pts)) {
        const n = Math.max(5, Math.round(seconds / 0.11)), seen = new Set();
        for (let k = 0; k <= n; k++) {
            const p = l.at(l.length * k / n), [x, y] = at(p), id = G.regionAt(C.shapes, toLL(p)), sea = id === -1 || (id < -1 && D.abroad[-2 - id].sea), t = when + k * seconds / n;
            A.border(x, y, t);
            if (wet) { if (k % 2) A.water(x, t); } else if (sea && k % 4 === 0) A.wave(x, t);
            if (!sea && !seen.has(id)) { seen.add(id); if (k && seen.size > 1) A.tone(A.pitch(y) * 1.5, 'triangle', 0.3, 0.3, x, t); }
        }
        return when + seconds + 0.15;
    }
    function nextLine(d) {
        own.line = own.line < 0 ? (d > 0 ? 0 : lines.length - 1) : G.mod(own.line + d, lines.length);
        const l = lines[own.line], text = `${l.name}, ${l.words}.`;
        const named = ready([l.name]), wait = named ? play([l.name], 0, 0) : 0, rest = named ? `${cap(l.words)}.` : text;
        if (named) { say('', text); later(wait, () => say(rest, text)); } else say(text);
        later(wait + 1 + rest.length * 0.065, () => playLine(l, l.river || l.length > 700 ? 5 : 3.5, 0, l.river));
    }

    // ---------- Your home point ----------
    function bearings() {
        const at = here();
        if (at.name === home.name) return voiced([at.name, PHRASES.isHome], 0, 0, `This is ${low(home.name)}, your home point. Shift B at another place makes that the home point.`);
        const a = bearing(home.ll, at.ll) * Math.PI / 180;
        A.tone(440, 'sine', 0.08, 0.2, 0);
        A.tone(A.pitch(Math.cos(a)), 'triangle', 0.5, 0.4, Math.sin(a), 0.2, Math.cos(a));
        const parts = [...(at.spot ? [] : [cap(at.name)]), ...spoken(home, at), PHRASES.fromHome];
        const text = `${at.kind === 'country' ? 'The middle of ' + low(at.name) : cap(low(at.name))} is ${from(home, at)}.`;
        if (!ready(parts)) return say(text);
        play(parts, Math.sin(a), 0.6, Math.cos(a));
        say('', text);
    }
    function setHome() {
        const at = here();
        home = { ...at, name: at.spot ? 'the spot you marked' : at.name };
        voiced([PHRASES.newHome, cap(home.name)], 0, 0, `Home point is now ${low(home.name)}. B tells you how far and which way you are from it.`);
    }

    // ---------- Tours ----------
    const tours = R.tours.map(t => {
        const all = t.stops.map(([name, text, at, of, by]) => ({ place: at ? { name, kind: 'stop', of, ll: at, p: C.toXY(at), i: G.regionAt(C.shapes, at) } : find(name), text, by }));
        if (t.capitals) {
            const hub = all[0].place;
            cities.filter(q => q.capital && q !== hub).sort((a, b) => dist(hub.ll, a.ll) - dist(hub.ll, b.ll)).forEach(q => all.push({ place: q, text: '' }));
        }
        all.forEach((s, k) => { if (!s.place) throw new Error(`${t.name}: no such stop, number ${k + 1}`);
            if (!k) return;
            const a = t.hub ? all[0].place : all[k - 1].place, b = s.place;
            if (typeof s.by === 'number' || typeof s.by === 'string') {                       // along a river
                const l = lines.find(q => q.name === (s.by === 1 ? 'The Euphrates' : s.by)), close = p => { let best = 0, d = Infinity; l.pts.forEach((q, j) => { const e = T.dist(p, q); if (e < d) { d = e; best = j; } }); return best; };
                s.leg = T.track([a.p, ...l.pts.slice(close(a.p), close(b.p) + 1), b.p]); s.wet = true;
            } else s.leg = T.track([a.p, ...(s.by || []).map(C.toXY), b.p]);
            s.from = a;
        });
        // A tour fills the ears once and the map stays still, so each step starts where the last one ended.
        const pts = all.flatMap(s => s.leg ? s.leg.pts : []), span = [0, 1].map(k => { const v = pts.map(p => p[k]); return [Math.min(...v), Math.max(...v)]; });
        const k = 0.95 / (Math.max(...span.map(([a, b]) => b - a)) / 2);
        return { ...t, stops: all, near: t.near && find(t.near), ear: p => span.map(([a, b], i) => Math.max(-1, Math.min(1, (p[i] - (a + b) / 2) * k))) };
    });
    const tour = () => tours[own.tour];
    function chooseTour(d) {
        own.mode = 'tour'; own.on = true; own.stop = -1;
        own.tour = own.tour < 0 ? (d > 0 ? 0 : tours.length - 1) : G.mod(own.tour + d, tours.length);
        own.here = tour().stops[0].place;
        if (own.onTour) own.onTour(own.tour);
        say(`Tour ${own.tour + 1} of ${tours.length}. ${tour().name}, ${tour().stops.length} stops. ${tour().intro} Press Right arrow to begin, or T for the next tour.`);
    }
    // On a tour around one country, distance and direction are given from that country. Otherwise they are from the stop before.
    const fromHub = s => tour().near && s.from && s.from !== tour().near && s.from.name !== tour().near.name;
    const legWords = s => s.leg ? `${cap(from(fromHub(s) ? tour().near : s.from, s.place))}.` : '';
    function goStop(k) {
        const t = tour();
        if (k < 0 || k >= t.stops.length) { A.finish(); return say(k < 0 ? 'Start of this tour.' : 'End of this tour. T for another, or Escape to explore from here.'); }
        const ahead = k === own.stop + 1, s = t.stops[k];
        own.stop = k; own.here = s.place;
        if (s.place.i >= 0) { st.home = s.place.i; $('state').value = s.place.i; }
        const wait = ahead && s.leg ? playLine(s.leg, Math.max(0.8, Math.min(2.4, s.leg.length / 350)), 0, s.wet, t.ear) : 0;
        const pos = t.ear(s.place.p), text = `Stop ${k + 1} of ${t.stops.length}. ${cap(title(s.place))}. ${legWords(s)} ${s.text}`.replace(/ +/g, ' ').trim();
        A.junction(...pos, wait);
        const base = fromHub(s) ? t.near : s.from, parts = [cap(s.place.name), ...(base ? spoken(base, s.place) : []), ...(base && base === t.near ? [PHRASES.fromSyria] : [])];
        if (ready(parts)) voiced(parts, pos[0], wait + 0.5, text, s.text);
        else { say('', text); later(wait + 0.4, () => say(text)); }
    }
    // Plays the whole tour on its own, naming each stop. Any key stops it.
    function playTour() {
        const t = tour(), next = k => {
            if (k >= t.stops.length) { A.finish(); return say('End of the tour.'); }
            const s = t.stops[k], wait = s.leg ? playLine(s.leg, Math.max(0.6, Math.min(1.6, s.leg.length / 450)), 0, s.wet, t.ear) : 0, pos = t.ear(s.place.p);
            own.stop = k; own.here = s.place;
            A.junction(...pos, wait);
            const name = [cap(s.place.name)], d = ready(name) ? play(name, pos[0], wait + 0.5) - wait - 0.5 : 0;
            if (d) say('', `${name[0]}.`); else later(wait + 0.4, () => say(`${cap(s.place.name)}.`));
            later(wait + (d ? d + 0.7 : 1.1 + s.place.name.length * 0.06), () => next(k + 1));
        };
        next(0);
    }

    // ---------- Keys ----------
    function more() {
        const at = here();
        if (own.mode === 'tour' && own.stop < 0) return say(tour().intro);
        if (at.kind === 'country' || at.spot) { if (!(at.i >= 0)) return say('Nothing to add here.'); return say(`${names[at.i]}. ${countryAbout(at.i)} ${citiesOf(at.i).length > 1 ? `Cities here: ${list(citiesOf(at.i).map(q => q.name))}.` : ''}`.trim()); }
        say(`${title(at)}. ${at.about || (own.mode === 'tour' ? tour().stops[own.stop].text : '')}`.trim());
    }
    function where() {
        const at = here(), tail = at.name === home.name ? '' : ` ${cap(from(home, at))}.`;
        A.spot(...ear(at.p));
        const parts = [cap(at.name), ...(at.name === home.name ? [PHRASES.isHome] : [...spoken(home, at), PHRASES.fromHome])];
        const head = own.mode === 'tour' ? (own.stop < 0 ? `Tour not started: ${tour().name}. ` : `Stop ${own.stop + 1} of ${tour().stops.length} on the tour, ${tour().name}. `) : '';
        voiced(parts, ear(at.p)[0], 0.7, `${head}${at.kind === 'country' ? `${at.name}, ${App.region(at.i)} of the Middle East` : title(at)}.${tail}`, head.trim());
    }
    function leave() { own.mode = null; own.here = null; }
    function toCountry(words = '') {
        const i = own.here && own.here.i >= 0 ? own.here.i : st.home;
        leave();
        own.lead = words;
        App.showCountry(i);
    }
    function toPlaces(words) {
        const q = own.here && places.includes(own.here) ? own.here : citiesOf(own.here && own.here.i >= 0 ? own.here.i : st.home)[0];
        own.mode = 'places';
        goTo(q, null, words);
    }
    const SHARED = 'C and Shift C go through the cities of this country. V and Shift V play the rivers, seas and mountains. B, how far and which way from your home point. Shift B makes this place the home point. T, guided tours. Enter tells you more. W, where am I. R repeats. H switches HRTF. ';
    const HELP = {
        country: `Country map. Arrow keys move to the next country. S and Shift S go through them by name. N, what surrounds this country. P zooms in so you can walk the border. M switches to cities and landmarks. O plays the outline of the whole region. ${SHARED}Escape leaves the map.`,
        places: `Cities and landmarks. Arrow keys go to the next one in that direction. S and Shift S go through them by name. N, the six nearest. P zooms in to this country. M or Escape goes back to countries. ${SHARED}`,
        tour: `On a tour. Right and Left arrows go to the next or previous stop. T and Shift T choose another tour. P plays the whole tour, naming each stop. N, the six nearest places. M or Escape leaves the tour and explores from here. ${SHARED.replace('T, guided tours. ', '')}`,
        zoomed: `Zoomed in. When tracing, Right and Left arrows follow the border, and Down and Up jump to the next corner or junction. When roaming, arrows move north, south, east and west. M switches between the two. P plays the outline. L, look around. N, what surrounds this country. K, next island. J turns the junction stops on or off. Minus and Equals change the step size. ${SHARED}Escape zooms back out.`,
    };
    const ARROWS = { ArrowUp: 0, ArrowRight: 90, ArrowDown: 180, ArrowLeft: 270 };
    const back = e => e.shiftKey ? -1 : 1;
    function actions() {
        const shared = { c: e => nextCity(back(e)), v: e => nextLine(back(e)), b: e => e.shiftKey ? setHome() : bearings(), t: e => chooseTour(back(e)), enter: more, '?': () => say(HELP[own.mode || (st.mode === 'country' ? 'country' : 'zoomed')] + (AMAP.feedback ? ' Control Shift F reports a problem.' : '')) };
        if (!own.mode) return { ...shared, n: () => st.home >= 0 && surroundings(st.home), ...(st.mode === 'country' && { m: () => toPlaces('Cities and landmarks. '), w: where, escape: () => $(own.exit).focus() }) };
        const zoomIn = () => leave();                                // map_app.js then handles P itself
        return { ...shared, n: nearby, w: where, m: () => toCountry(own.mode === 'tour' ? 'Left the tour. ' : 'Countries. '), escape: () => toCountry(own.mode === 'tour' ? 'Left the tour. ' : 'Countries. '),
                 ...(own.mode === 'places' && { s: e => goTo(byName[G.mod(byName.indexOf(own.here) + back(e), byName.length)], own.here), p: zoomIn }), ...(own.mode === 'tour' && { p: playTour }) };
    }
    // Returns true when the key is dealt with here. Anything else goes on to map_app.js.
    function key(e) {
        if (!own.active) return true;
        A.init();
        const deg = ARROWS[e.key];
        if (deg !== undefined) {
            if (!own.mode) return false;
            e.preventDefault();
            if (e.repeat) return true;
            hush();
            if (own.mode === 'places') toward(deg);
            else goStop(own.stop + (deg === 90 || deg === 180 ? 1 : -1));
            return true;
        }
        const k = e.key.toLowerCase(), act = actions()[k];
        if (!act) return !!own.mode && !['r', 'h', 'tab'].includes(k) && k.length === 1;      // other letters do nothing here
        if (own.mode === 'places' && k === 'p' && !(own.here.i >= 0)) { e.preventDefault(); if (!e.repeat) { hush(); say('This is at sea. Go to a place on land to zoom in.'); } return true; }
        if (own.mode === 'places' && k === 'p') { if (!e.repeat) leave(); return false; }
        e.preventDefault();
        if (e.repeat) return true;
        hush();
        act(e);
        return true;
    }

    // ---------- While roaming or tracing ----------
    function roam(a, b, step) {
        own.heard = [];
        const p = C.toXY(a), q = C.toXY(b), out = [], path = T.track([p, q]);
        const rivers = lines.filter(l => l.river && T.crossings(path, l).length);
        if (rivers.length) { A.water(ear(q)[0]); out.push(`Crossed ${list(rivers.map(r => low(r.name)))}`); own.heard.push(...rivers.map(r => r.name)); }
        const near = places.filter(l => l.kind !== 'sea').map(l => ({ l, d: dist(b, l.ll) })).sort((x, y) => x.d - y.d)[0], reach = Math.min(12, step * 0.71);
        if (near.d <= reach) { A.junction(...ear(near.l.p), 0.15); own.heard.push(near.l.name, ...(near.d < 1 ? [] : [milesClip(rounded(near.d)), G.compass(bearing(b, near.l.ll))])); out.push(near.d < 1 ? `${near.l.name} is right here` : `${near.l.name}, ${far(near.d)} ${G.compass(bearing(b, near.l.ll))}`); }
        return out.length ? out.join('. ') + '.' : '';
    }
    // What a step while roaming came to: the country or sea entered, then what roam() found.
    const tell = (entered, text) => voiced([...entered.map(cap), ...own.heard], 0, 0.5, text);
    function across(i, j) {
        const note = j >= 0 || j < -1 ? R.disputed[[names[i], nameOf(j)].sort().join('|')] : '';
        return nameOf(j) + (note ? `, ${note}` : '');
    }

    // ---------- The page ----------
    const el = (tag, text) => Object.assign(document.createElement(tag), { textContent: text });
    function countriesText() {
        return names.flatMap((n, i) => [el('h3', n), el('p', `${countryAbout(i)} ${neighborWords(i)}`), el('p', `Cities: ${list(citiesOf(i).map(q => q.name))}.`)]);
    }
    function tourText(k) {
        const t = tours[k], ol = el('ol', '');
        t.stops.forEach(s => ol.append(el('li', `${cap(title(s.place))}. ${s.leg ? cap(from(s.from, s.place)) + '. ' : ''}${s.text}`)));
        return [el('h3', t.name), el('p', t.intro), ol];
    }
    if ($('as-text')) $('as-text').replaceChildren(...countriesText());
    // For a page that offers this map beside others, such as bible.html.
    function use(on) { own.active = on; hush(); leave(); if (on) st.mode = 'country'; }
    const press = fn => { A.init(); hush(); fn(); };
    const controls = {
        start: k => press(() => { own.tour = k; chooseTour(0); }), touring: () => own.mode === 'tour',
        previous: () => press(() => goStop(own.stop - 1)), next: () => press(() => goStop(own.stop + 1)), more: () => press(more), play: () => press(playTour), stop: hush,
    };
    $('state').addEventListener('change', leave);
    const first = idOf(R.start);
    st.home = first; $('state').value = first;
    return { use, controls, countriesText, tourText, own, places, cities, lines, tours, find, from, neighborWords, countryAbout, HELP, get home() { return home; }, key, roam, across, tell, leave, country: showCountry, PHRASES, milesClip, rounded };
})();
