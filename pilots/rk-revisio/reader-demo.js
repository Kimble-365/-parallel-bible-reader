'use strict';

window.RkRevisionDemo = (() => {
    const id = 'rk-revision-demo';
    const note = 'RK-DEMO-001 · Synteettinen kysymys Jumalan rakkaudesta maailmaan. Viite Joh. 3:16.';
    const allowed = ['localhost', '127.0.0.1', '[::1]'].includes(location.hostname);
    const meta = {
        id, label: 'RK-revision notes', title: 'RK-revision notes',
        language: 'fi', latin_language: 'fi', script: 'Latin', direction: 'ltr',
        scope: 'Synthetic local pilot', available: true, book_codes: ['JHN'],
        positions: [['JHN', 3]], has_transliteration: false, private_local: true
    };
    let rows = null;
    async function importFixture(file) {
        if (!allowed || !file || file.size > 4096) throw Error('A local synthetic test file is required.');
        let input = file;
        if (file.name.endsWith('.gz')) {
            input = new Response(file.stream().pipeThrough(new DecompressionStream('gzip')));
        }
        const reader = input instanceof Response ? input.body.getReader() : input.stream().getReader();
        const decoder = new TextDecoder('utf-8', {fatal:true});
        let text = '', size = 0;
        try {
            for (;;) {
                const {done, value} = await reader.read();
                if (done) break;
                size += value.byteLength;
                if (size > 4096) throw Error('The expanded test file is too large.');
                text += decoder.decode(value, {stream:true});
            }
            text += decoder.decode();
        } finally {
            await reader.cancel();
            reader.releaseLock();
        }
        const data = JSON.parse(text);
        if (data.format !== 'rk-revision-demo/1' || data.synthetic !== true || data.case !== 'RK-DEMO-001'
            || JSON.stringify(data.books) !== JSON.stringify({JHN: {[id]: [[3,16,note,note]]}})) {
            throw Error('Use the RK-DEMO-001 synthetic file.');
        }
        rows = data.books.JHN[id];
    }
    return {id, allowed, meta, importFixture, rows: code => code === 'JHN' ? rows : null};
})();
