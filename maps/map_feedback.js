/* map_feedback.js - AudioMaps: report a problem from anywhere on the page, with Control+Shift+F or the Report a problem button.
   Modelled on kc_feedback.js in Keyboard Commander. A report goes to a private Google Sheet, with the map and stop you were on,
   the last things the map said and the last keys pressed on the map. One that can't be sent is kept in this browser and sent later.
   The box is an application region, like the map, so that Escape reaches it while NVDA is in focus mode. */
AMAP.feedback = (() => {
    // Where reports go: the receiver of the "Keyboard Commander feedback" sheet. For a separate sheet, put its web app address here.
    const URL = 'https://script.google.com/macros/s/AKfycbwEV9SSuEod2ZVCTe6o1t-CzSuRvraiQ3I4kdcRHqSpWnmC4uD38Rjykn7_0cbg1BIqWw/exec';
    const LABEL = 'Audio maps';                      // goes in the sheet's "deck" column, to tell these from the game's
    const WHO = 'audiomaps_feedback_who', QUEUE = 'audiomaps_feedback_queue', SPOKEN = 12, KEYS = 40, TIMEOUT = 20000;
    const READERS = ["I'd rather not say", 'NVDA', 'JAWS', 'Narrator', 'VoiceOver', 'Another screen reader', "I don't use a screen reader"];
    const $ = id => document.getElementById(id);
    const spoken = [], keys = [];
    let open = false, busy = false, draft = '', back = null, where = {}, els = null, timer = 0;

    function note(list, item, max) {
        const last = list[list.length - 1];
        if (last && last.item === item) { last.n++; return; }
        list.push({ item, n: 1 });
        if (list.length > max) list.shift();
    }
    const joined = (list, sep) => list.map(q => q.n > 1 ? `${q.item} x${q.n}` : q.item).join(sep);
    // The readout on the map always holds the whole of the last message, recorded or not.
    new MutationObserver(() => { const text = $('readout').textContent.trim(); if (text) note(spoken, text.slice(0, 400), SPOKEN); })
        .observe($('readout'), { childList: true, characterData: true, subtree: true });

    // ---------- Keys ----------
    window.addEventListener('keydown', e => {
        if (open) { e.stopImmediatePropagation(); return boxKey(e); }
        if (e.ctrlKey && e.shiftKey && !e.altKey && !e.metaKey && e.key.toLowerCase() === 'f') {
            e.preventDefault();
            e.stopImmediatePropagation();
            if (!e.repeat) show();
            return;
        }
        if (document.activeElement === $('map') && !['Shift', 'Control', 'Alt', 'Meta'].includes(e.key))
            note(keys, `${e.ctrlKey ? 'Control+' : ''}${e.altKey ? 'Alt+' : ''}${e.shiftKey ? 'Shift+' : ''}${e.key === ' ' ? 'Space' : e.key}`, KEYS);
    }, true);
    function boxKey(e) {
        const at = document.activeElement, order = [els.text, els.name, els.reader, els.send, els.cancel];
        if (at === els.reader && (e.key === 'F4' || (e.altKey && /^Arrow/.test(e.key)))) return e.preventDefault();      // the list never opens
        if (e.key === 'F5') return e.preventDefault();                                                                  // would lose what is typed
        if (e.key === 'Escape') {
            e.preventDefault();
            if (!busy && !e.repeat) close(els.text.value.trim() ? 'Cancelled. Your text is kept for next time.' : 'Cancelled.');
        } else if (e.key === 'Tab') {
            e.preventDefault();
            order[(Math.max(0, order.indexOf(at)) + (e.shiftKey ? order.length - 1 : 1)) % order.length].focus();
        } else if (e.key === ' ' && at === els.reader) {
            e.preventDefault();
            tell(`${els.reader.value} is chosen. Up and Down Arrow change it. Press Enter to send your report.`);
        } else if (e.key === 'Enter' && at !== els.cancel && !(e.shiftKey && at === els.text)) {
            e.preventDefault();
            if (busy || e.repeat) return;
            // The first time, Enter goes through the two questions before it sends.
            if (els.text.value.trim() && !who().reader && at === els.text) els.name.focus();
            else if (els.text.value.trim() && !who().reader && at === els.name) els.reader.focus();
            else send();
        }
    }

    // ---------- The box ----------
    function build() {
        const box = document.createElement('div');
        box.id = 'feedback-box';
        box.setAttribute('role', 'application');
        box.setAttribute('aria-label', 'Report a problem');
        box.innerHTML = `<h2 aria-hidden="true">Report a problem</h2>
            <label for="fb-text"></label><textarea id="fb-text" rows="5" maxlength="4000" aria-describedby="fb-about"></textarea>
            <p id="fb-about"></p>
            <label for="fb-name"></label><input type="text" id="fb-name" maxlength="60" autocomplete="off" spellcheck="false">
            <label for="fb-reader"></label><select id="fb-reader" size="4"></select>
            <p><button type="button" id="fb-send">Send</button> <button type="button" id="fb-cancel">Cancel</button></p>
            <p id="fb-state" aria-hidden="true"></p>`;
        document.body.append(box);
        els = { box, ...Object.fromEntries(['text', 'about', 'name', 'reader', 'send', 'cancel', 'state'].map(k => [k, $('fb-' + k)])) };
        els.reader.append(...READERS.map(r => new Option(r)));
        els.send.addEventListener('click', () => { if (!busy) send(); });
        els.cancel.addEventListener('click', () => { if (!busy) close('Cancelled.'); });
        // A mouse click beside the fields must not leave the keyboard nowhere.
        box.addEventListener('focusout', () => setTimeout(() => { if (open && document.hasFocus() && !box.contains(document.activeElement)) els.text.focus(); }, 0));
    }
    function show() {
        if (open) return;
        where = place();
        back = document.activeElement;
        $('stop').click();                                   // quiet while you type
        if (!els) build();
        const me = who(), first = !me.reader, label = (id, text) => { els.box.querySelector(`label[for="${id}"]`).textContent = text; };
        els.text.value = draft;
        els.name.value = me.name || '';
        els.reader.value = me.reader || READERS[0];
        label('fb-text', `Field 1 of 3. Type what went wrong, or any other comment, then press Enter ${first ? 'for the next field' : 'to send'}. Escape cancels.`);
        label('fb-name', `Field 2 of 3. Your name, if you like. ${first ? 'Press Enter for the next field.' : 'Enter sends.'}`);
        label('fb-reader', 'Field 3 of 3. Which screen reader do you use? Up and Down Arrow choose. Enter sends your report.');
        els.about.textContent = `${first ? 'Two short questions follow, asked only once: your name and your screen reader. ' : ''}Your browser version, the map and stop you were on, the last things the map said and the last keys you pressed on it are sent too.`;
        els.state.textContent = '';
        open = true;
        els.box.hidden = false;
        els.text.focus();
    }
    function close(line) {
        draft = els.text.value;
        open = false;
        els.box.hidden = true;
        (back && back !== document.body && back.isConnected ? back : $('map')).focus();
        clearTimeout(timer);
        timer = setTimeout(() => tell(line + (document.activeElement === $('map') ? ' You are back on the map. R repeats where you were.' : '')), 250);      // after the screen reader has said where the focus went
    }
    // Spoken through the page's own live region, but not shown on the map, so that R still repeats the map's last message.
    function tell(text) {
        if (els) els.state.textContent = text;
        $('live').textContent = '';
        clearTimeout(timer);
        timer = setTimeout(() => { $('live').textContent = text; }, 80);
    }

    // ---------- The report ----------
    function who() { try { return JSON.parse(localStorage.getItem(WHO)) || {}; } catch (err) { return {}; } }
    function queue() { try { return JSON.parse(localStorage.getItem(QUEUE)) || []; } catch (err) { return []; } }
    const chosen = id => { const o = $(id).selectedOptions[0]; return o ? o.textContent : ''; };
    function place() {
        const st = AMAP.bibleApp.st, T = AMAP.extra, today = T && T.own.active;
        const mode = today ? T.own.mode || AMAP.app.st.mode : st.mode, stop = today ? T.own.stop : st.i;
        const touring = mode === 'tour';
        return {
            where: `${document.activeElement === $('map') ? 'On the map' : 'On the page'}, ${mode === 'none' ? 'not started' : mode}`,
            mission: chosen('map-choice'),                   // the sheet's columns have the game's names
            level: touring ? `${chosen('journey')}, ${stop < 0 ? 'before the first stop' : `stop ${stop + 1}`}` : '',
            screen: $('readout').textContent,
        };
    }
    function report() {
        const me = who(), version = document.querySelector('meta[name="version"]');
        return {
            id: `maps-${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 8)}`,
            feedback: els.text.value.trim(), who: me.name || '', reader: me.reader || '', deck: LABEL,
            version: version ? version.content : '', browser: navigator.userAgent, sent: new Date().toString(),
            spoken: joined(spoken, '\n'), keys: joined(keys, ' '), ...where,
        };
    }
    async function post(r) {
        const stop = new AbortController(), wait = setTimeout(() => stop.abort(), TIMEOUT);
        try {
            // Plain text: Google's script can't answer the check a browser makes before sending JSON.
            const answer = await fetch(URL, { method: 'POST', body: JSON.stringify(r), headers: { 'Content-Type': 'text/plain;charset=utf-8' }, signal: stop.signal, credentials: 'omit' });
            return (await answer.json()).ok === true;
        } catch (err) { return false; } finally { clearTimeout(wait); }
    }
    async function send() {
        if (!els.text.value.trim()) { els.text.focus(); return tell('Nothing typed yet. Type your report, then press Enter.'); }
        try { localStorage.setItem(WHO, JSON.stringify({ name: els.name.value.trim(), reader: els.reader.value })); } catch (err) { /* asked again next time */ }
        const r = report();
        busy = true;
        tell('Sending.');
        const ok = await post(r);
        busy = false;
        let line = 'Report sent, thank you.';
        if (!ok) {
            try {
                localStorage.setItem(QUEUE, JSON.stringify([...queue(), r].slice(-20)));
                line = 'It could not be sent right now. Your report is saved, and will be sent the next time you open this page.';
            } catch (err) { return tell('It could not be sent. Press Enter to try again, or Escape to cancel.'); }
        }
        els.text.value = '';
        close(line);
        if (ok) sendQueue();
    }
    // Reports from an earlier time without a connection. The receiver ignores one it already has.
    let sending = false;
    async function sendQueue() {
        if (sending) return;
        sending = true;
        for (const r of queue()) {
            if (!await post(r)) break;
            localStorage.setItem(QUEUE, JSON.stringify(queue().filter(q => q.id !== r.id)));
        }
        sending = false;
    }
    window.addEventListener('online', sendQueue);
    sendQueue();
    $('report').addEventListener('click', show);
    return { show };
})();
