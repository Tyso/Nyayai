// Browser API client, case workspace and report rendering.
let token = '', current = null;
const $ = id => document.getElementById(id);
async function api(path, method = 'GET', body) {
    let headers = { Authorization: 'Bearer ' + token };
    if (body && !(body instanceof FormData)) {
        headers['Content-Type'] = 'application/json';
        body = JSON.stringify(body);
    }
    let r = await fetch('/api/' + path, { method, headers, body });
    let d = await r.json();
    if (!r.ok)
        throw Error(typeof d.detail === 'string' ? d.detail : 'Request failed');
    return d;
}
async function run(fn) {
    $('status').textContent = 'Working…';
    try {
        await fn();
        $('status').textContent = 'Ready';
    }
    catch (e) {
        $('status').textContent = e.message;
    }
}

function auth(mode) {
    run(async () => {

        const email = $('email').value.trim();
        const password = $('password').value;

        if (!email) {
            throw new Error('Please enter your email.');
        }

        if (password.length < 12 || password.length > 128) {
            throw new Error(
                'Password must contain 12 to 128 characters.'
            );
        }

        const d = await api(mode, 'POST', {
            email: email,
            password: password
        });

        if (d.token) {
            token = d.token;
            sessionStorage.setItem('token', token);

            $('password').value = '';

            await list();

            alert('Login successful!');
        } else {
            $('password').value = '';
            alert('Account created. Re-enter your password to sign in.');
            $('password').focus();
        }
    });
}

function logout() {
    run(async () => {
        await api('logout', 'POST');
        token = '';
        $('cases').replaceChildren();
        $('result').replaceChildren();
        $('review').value = '';
        $('problem').value = '';
        $('file').value = '';
    });
}
function el(tag, text, parent) {
    let n = document.createElement(tag);
    n.textContent = text;
    parent.append(n);
    return n;
}
async function list() {
    let p = $('cases');
    p.replaceChildren();
    for (let c of await api('cases')) {
        let b = el('button', c.title, p);
        b.onclick = () => run(async () => show(await api('cases/' + c.id), c.id));
        let d = el('button', 'Delete', p);
        d.onclick = () => run(async () => {
            if (confirm('Delete saved case?')) {
                await api('cases/' + c.id, 'DELETE');
                $('result').replaceChildren();
                await list();
            }
        });
    }
}
function extract() {
    run(async () => {
        if (!$('consent').checked || !$('file').files[0])
            throw Error('Select a redacted document and consent first');
        let f = new FormData();
        f.append('file', $('file').files[0]);
        $('review').value = JSON.stringify(await api('extract', 'POST', f), null, 2);
    });
}
function analyze() {
    run(async () => {
        if (!$('consent').checked)
            throw Error('Consent to AI processing required');
        let d = await api('cases', 'POST', { title: $('title').value, state: $('state').value, date: $('date').value, problem: $('problem').value, reviewed_document: $('review').value });
        show(d, d.id);
        await list();
    });
}
function show(d, id) {
    let p = $('result');
    p.replaceChildren();
    el('h2', 'Case analysis', p);
    let a = d.analysis;
    el('p', String(a.summary || ''), p);
    for (let k of ['claims', 'next_steps', 'evidence']) {
        el('h3', k.replace('_', ' '), p);
        for (let x of Array.isArray(a[k]) ? a[k] : []) {
            let row = el('article', '', p);
            if (k === 'evidence') {
                let c = document.createElement('input');
                c.type = 'checkbox';
                c.style.width = 'auto';
                row.append(c);
            }
            el('span', String(x.text || x.document || '') + ' ' + String(x.purpose || '') + ' ' + (x.sources || []).join(', '), row);
        }
    }
    el('p', JSON.stringify(a.limitations || ''), p);
    el('h3', 'Source passages', p);
    for (let s of d.sources) {
        let row = el('article', s.id + ' · ' + s.title + ' · PDF page ' + s.page, p);
        if (s.url.startsWith('https://')) {
            let l = el('a', 'Open official source', row);
            l.href = s.url;
            l.target = '_blank';
            l.rel = 'noopener noreferrer';
        }
        el('p', s.text, row);
    }
    let b = el('button', 'Export JSON report', p);
    b.onclick = () => {
        let u = URL.createObjectURL(new Blob([JSON.stringify(d, null, 2)], { type: 'application/json' }));
        let l = document.createElement('a');
        l.href = u;
        l.download = 'case-report.json';
        l.click();
        URL.revokeObjectURL(u);
    };
    el('small', 'Citation IDs checked for existence only; consult a lawyer for verification.', p);
}
document.getElementById("action-1").addEventListener("click", () => auth('register'));
document.getElementById("action-2").addEventListener("click", () => auth('login'));
document.getElementById("action-3").addEventListener("click", () => logout());
document.getElementById("action-4").addEventListener("click", () => extract());
document.getElementById("action-5").addEventListener("click", () => analyze());
