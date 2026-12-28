/* map_audio.js - AudioMaps: west/east is left/right, north/south is high/low pitch.
   Blip style follows the baseball project. x and y run from -1 to 1 within a state. */
globalThis.AMAP = globalThis.AMAP || {};

AMAP.audio = {
    ctx: null,
    hrtf: true,
    live: new Set(),
    clips: {},                                       // decoded place names

    init() {
        if (!this.ctx) this.ctx = new AudioContext();
        this.ctx.resume();
        this.loadVoice();
    },
    loadVoice() {
        const fresh = Object.entries(AMAP.voice || {});
        if (!fresh.length) return this.voiceReady;
        AMAP.voice = {};                             // a page may add more recordings later, such as for another map
        return this.voiceReady = Promise.all([this.voiceReady, ...fresh.map(async ([name, b64]) => {
            try { this.clips[name] = await this.ctx.decodeAudioData(Uint8Array.from(atob(b64), c => c.charCodeAt(0)).buffer); }
            catch (err) { console.warn('No clip for ' + name, err); }
        })]);
    },
    pitch: y => 220 * Math.pow(4, (Math.max(-1, Math.min(1, y)) + 1) / 2),   // 220 to 880 Hz

    // A left-right position, as HRTF or plain stereo. With y as well, x and y point all the way round the listener:
    // north is ahead and south is behind, where the treble is softened so that behind is easier to tell from ahead.
    place(x, y) {
        const ctx = this.ctx;
        x = Math.max(-1, Math.min(1, x));
        if (y !== undefined) {
            const pan = this.hrtf ? new PannerNode(ctx, { panningModel: 'HRTF', positionX: x, positionY: 0, positionZ: -y, rolloffFactor: 0 }) : new StereoPannerNode(ctx, { pan: x * 0.95 });
            if (y >= 0) return pan;
            const soft = new BiquadFilterNode(ctx, { type: 'highshelf', frequency: 3000, gain: 8 * y });
            pan.connect(soft);
            return { input: pan, connect: to => soft.connect(to), disconnect() { pan.disconnect(); soft.disconnect(); } };
        }
        if (!this.hrtf) return new StereoPannerNode(ctx, { pan: x * 0.95 });
        const a = x * 80 * Math.PI / 180;              // stay in front to avoid front/back confusion
        return new PannerNode(ctx, { panningModel: 'HRTF', positionX: Math.sin(a), positionY: 0, positionZ: -Math.cos(a) });
    },
    // Speaks a recorded name from its direction. Returns its length in seconds, or 0 with no recording.
    name(name, x, when = 0, gain = 1, y) {
        const buffer = this.clips[name];
        if (!buffer || !this.ctx) return 0;
        const src = new AudioBufferSourceNode(this.ctx, { buffer }), g = new GainNode(this.ctx, { gain }), pan = this.place(x, y);
        src.connect(g).connect(pan.input || pan);
        pan.connect(this.ctx.destination);
        src.start(this.ctx.currentTime + when);
        this.live.add(src);
        src.onended = () => { this.live.delete(src); pan.disconnect(); };
        return buffer.duration;
    },
    tone(freq, type, dur, gain, x, when = 0, y) {
        const ctx = this.ctx;
        if (!ctx) return;
        const t = ctx.currentTime + when;
        const osc = ctx.createOscillator(), g = ctx.createGain(), pan = this.place(x, y);
        osc.type = type;
        osc.frequency.value = freq;
        g.gain.setValueAtTime(0.0001, t);
        g.gain.linearRampToValueAtTime(gain, t + 0.005);
        g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
        osc.connect(g).connect(pan.input || pan);
        pan.connect(ctx.destination);
        osc.start(t);
        osc.stop(t + dur);
        this.live.add(osc);
        osc.onended = () => { this.live.delete(osc); pan.disconnect(); };
    },
    stop() { this.live.forEach(o => o.stop()); },

    border(x, y, when)  { this.tone(this.pitch(y), 'triangle', 0.14, 0.4, x, when); },
    inside(x, y)        { this.tone(this.pitch(y), 'sine', 0.09, 0.3, x); },
    outside(x, y)       { this.tone(this.pitch(y), 'sawtooth', 0.07, 0.08, x); },
    corner(x, y, when = 0) {
        this.border(x, y, when);
        this.tone(1800, 'square', 0.03, 0.12, x, when);
        this.tone(1800, 'square', 0.03, 0.12, x, when + 0.07);
    },
    bend(x, y, when) {                               // a corner while the outline plays: one faint tick
        this.border(x, y, when);
        this.tone(1800, 'square', 0.02, 0.03, x, when);
    },
    junction(x, y, when = 0) {                       // where the neighbor changes: a small rising chime
        this.tone(this.pitch(y), 'triangle', 0.35, 0.4, x, when);
        this.tone(this.pitch(y) * 1.5, 'triangle', 0.35, 0.3, x, when + 0.12);
    },
    // City streets by size: main roads have a deep layer under them, ordinary streets are the plain blip, and
    // lanes and footpaths are a light tap. A river underneath adds a slow, watery ripple.
    street(size, x, y, when) {
        if (size === 1) return this.tone(this.pitch(y), 'sine', 0.06, 0.22, x, when);
        this.border(x, y, when);
        if (size === 3) this.tone(this.pitch(y) / 4, 'sawtooth', 0.12, 0.14, x, when);
    },
    water(x, when) {
        this.tone(330, 'sine', 0.3, 0.2, x, when);
        this.tone(347, 'sine', 0.3, 0.2, x, when);
    },
    // Filtered noise that swells and fades, for waves and wind.
    noise(freq, dur, gain, x, when = 0) {
        const ctx = this.ctx;
        if (!ctx) return;
        if (!this.hiss) {
            this.hiss = ctx.createBuffer(1, ctx.sampleRate * 2, ctx.sampleRate);
            const d = this.hiss.getChannelData(0);
            for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
        }
        const t = ctx.currentTime + when, src = new AudioBufferSourceNode(ctx, { buffer: this.hiss, loop: true }), f = new BiquadFilterNode(ctx, { type: 'lowpass', frequency: freq }), g = new GainNode(ctx, { gain: 0.0001 }), pan = this.place(x);
        g.gain.setValueAtTime(0.0001, t);
        g.gain.linearRampToValueAtTime(gain, t + dur * 0.4);
        g.gain.linearRampToValueAtTime(0.0001, t + dur);
        src.connect(f).connect(g).connect(pan).connect(ctx.destination);
        src.start(t);
        src.stop(t + dur);
        this.live.add(src);
        src.onended = () => { this.live.delete(src); pan.disconnect(); };
    },
    step(x, when) { this.noise(260, 0.07, 1.1, x, when); },                 // a footfall on a road
    wave(x, when, creak) {                                                  // a wave, sometimes with creaking timber
        this.noise(900, 0.5, 0.3, x, when);
        if (creak) [92, 104, 98].forEach((f, i) => this.tone(f, 'sawtooth', 0.09, 0.18, x, when + 0.1 + i * 0.07));
    },
    storm(x, dur) {                                                         // gusts of wind, with thunder rolling under them
        for (let t = 0; t < dur; t += 0.8) this.noise(1800, 1.1, 0.35, x + (t % 1.6 ? 0.4 : -0.4), t);
        this.noise(110, 1.6, 1, x - 0.3, dur * 0.15);
        this.noise(90, 1.8, 1, x + 0.3, dur * 0.55);
    },
    cross(x) {
        this.tone(130, 'square', 0.12, 0.25, x);
        this.tone(195, 'square', 0.14, 0.25, x, 0.09);
    },
    // Where a place sits: a soft reference tick, then a longer note at the place itself.
    spot(x, y, fromX = 0, fromY = 0) {
        this.tone(this.pitch(fromY), 'sine', 0.06, 0.15, fromX);
        this.tone(this.pitch(y), 'triangle', 0.5, 0.4, x, 0.18);
    },
    finish() { this.tone(100, 'triangle', 0.2, 0.4, 0); },
};
