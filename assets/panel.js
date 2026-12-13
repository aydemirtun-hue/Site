// KreatifSan panel demosu — tüm veriler örnektir ve tarayıcıda tutulur.
(function () {
  'use strict';
  var KEY = 'ks-panel-demo-v1';
  var SKEY = 'ks-panel-demo-user';
  var LIMIT = 200;
  var MONTHS = ['Ocak', 'Şubat', 'Mart'];

  var ROLES = [
    { id: 'yonetici', name: 'Yönetici' },
    { id: 'lider', name: 'Ekip lideri' },
    { id: 'calisan', name: 'Çalışan' },
    { id: 'misafir', name: 'Misafir' }
  ];
  var MODULES = [
    { id: 'asistan', name: 'Asistan', desc: 'Yapay zekaya iş yazdırma' },
    { id: 'belgeler', name: 'Belgeler', desc: 'Toplanan evraklar' },
    { id: 'analiz', name: 'Analiz', desc: 'Grafik ve raporlar' },
    { id: 'kullanicilar', name: 'Kullanıcılar', desc: 'Kişi ekleme ve kapatma' },
    { id: 'yetkiler', name: 'Yetkiler', desc: 'Kimin neyi göreceği' }
  ];

  function seed() {
    var docs = [
      ['Fatura', 'Atlas Kırtasiye', 'Ocak', 4200, 'E-posta'],
      ['Fatura', 'Mavi Lojistik', 'Ocak', 12850, 'E-posta'],
      ['Fatura', 'Ege Enerji', 'Ocak', 6900, 'Klasör'],
      ['Sözleşme', 'Deniz Yazılım', 'Ocak', null, 'E-posta', 'Aralık 2027'],
      ['Fatura', 'Atlas Kırtasiye', 'Şubat', 3900, 'WhatsApp'],
      ['Fatura', 'Mavi Lojistik', 'Şubat', 14100, 'E-posta'],
      ['Fatura', 'Ege Enerji', 'Şubat', 7450, 'Klasör'],
      ['İrsaliye', 'Kuzey Ambalaj', 'Şubat', null, 'WhatsApp'],
      ['Fatura', 'Kuzey Ambalaj', 'Şubat', 9800, 'E-posta'],
      ['Fatura', 'Atlas Kırtasiye', 'Mart', 4650, 'E-posta'],
      ['Fatura', 'Mavi Lojistik', 'Mart', 15900, 'E-posta'],
      ['Fatura', 'Ege Enerji', 'Mart', null, 'Klasör', null, true],
      ['Fatura', 'Kuzey Ambalaj', 'Mart', null, 'E-posta', null, true],
      ['Fatura', 'Deniz Yazılım', 'Mart', 18500, 'E-posta'],
      ['Teklif', 'Bora Matbaa', 'Mart', 7200, 'WhatsApp'],
      ['Sözleşme', 'Mavi Lojistik', 'Mart', null, 'Klasör', 'Haziran 2027'],
      ['Fatura', 'Bora Matbaa', 'Mart', null, 'WhatsApp', null, true]
    ].map(function (d, i) {
      return { id: 'b' + (i + 1), type: d[0], firm: d[1], month: d[2], amount: d[3], source: d[4], until: d[5] || null, status: d[6] ? 'Eksik' : 'Tamam' };
    });
    var people = [
      ['Ayşe Kaya', 'yonetici', 'yonetici'], ['Mehmet Demir', 'lider', 'lider'], ['Elif Şahin', 'calisan', 'calisan'],
      ['Can Yıldız', 'misafir', 'misafir'], ['Zeynep Arslan', 'zeynep.a', 'calisan'], ['Burak Çelik', 'burak.c', 'calisan'],
      ['Selin Koç', 'selin.k', 'lider'], ['Emre Aydın', 'emre.a', 'calisan'], ['Deniz Öztürk', 'deniz.o', 'calisan'],
      ['Gizem Polat', 'gizem.p', 'calisan'], ['Kerem Aksoy', 'kerem.a', 'misafir'], ['Merve Kılıç', 'merve.k', 'calisan']
    ].map(function (p) { return { name: p[0], login: p[1], role: p[2], active: true, pass: 'demo123' }; });
    return {
      docs: docs,
      users: people,
      perms: {
        yonetici: ['asistan', 'belgeler', 'analiz', 'kullanicilar', 'yetkiler'],
        lider: ['asistan', 'belgeler', 'analiz'],
        calisan: ['asistan', 'belgeler'],
        misafir: ['belgeler']
      }
    };
  }

  var mem = null;
  function load() {
    if (mem) return mem;
    try { var raw = localStorage.getItem(KEY); if (raw) mem = JSON.parse(raw); } catch (e) { mem = null; }
    if (!mem || !mem.docs || !mem.users || !mem.perms) mem = seed();
    return mem;
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(mem)); } catch (e) { /* yalnızca bellekte tutulur */ } }
  function sessionGet() { try { return sessionStorage.getItem(SKEY); } catch (e) { return window.__ksUser || null; } }
  function sessionSet(v) { try { if (v) sessionStorage.setItem(SKEY, v); else sessionStorage.removeItem(SKEY); } catch (e) { window.__ksUser = v; } }

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function tl(n) { return n == null ? '—' : n.toLocaleString('tr-TR') + ' ₺'; }
  function roleName(id) { for (var i = 0; i < ROLES.length; i++) if (ROLES[i].id === id) return ROLES[i].name; return id; }
  function lower(s) { return s.toLocaleLowerCase('tr-TR'); }
  var POSS = { 'Fatura': 'faturası', 'Sözleşme': 'sözleşmesi', 'İrsaliye': 'irsaliyesi', 'Teklif': 'teklifi' };
  function poss(type) { return POSS[type] || lower(type); }
  function toast(msg) {
    var t = document.createElement('div'); t.className = 'pd-toast'; t.setAttribute('role', 'status'); t.textContent = msg;
    document.body.appendChild(t); setTimeout(function () { t.remove(); }, 2600);
  }

  var app = document.getElementById('app');
  var current = null;
  var view = null;
  var chatLog = [];

  function me() {
    var d = load(); var login = sessionGet();
    for (var i = 0; i < d.users.length; i++) if (d.users[i].login === login && d.users[i].active) return d.users[i];
    return null;
  }
  function allowed(user) { return load().perms[user.role] || []; }

  // ---------- Giriş ----------
  function renderLogin(err) {
    app.innerHTML =
      '<div class="pd-login"><div class="pd-card">' +
      '<a class="logo" href="index.html"><svg class="logo-mark" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#2b3bd6"/><path d="M10 7v18M10 17l9-10M13.5 13.5L21 25" stroke="#fff" stroke-width="3.2" stroke-linecap="round" fill="none"/><circle cx="24.5" cy="9" r="3" fill="#ffd23f"/></svg><span>KreatifSan Panel</span></a>' +
      '<h1>Giriş yapın</h1><p>Panele kullanıcı ID\'niz ve şifrenizle girin.</p>' +
      '<form id="lf" novalidate><div class="field"><label for="lid">Kullanıcı ID</label><input id="lid" autocomplete="username" required></div>' +
      '<div class="field"><label for="lpw">Şifre</label><input id="lpw" type="password" autocomplete="current-password" required></div>' +
      '<p class="pd-err" id="lerr" role="alert">' + esc(err || '') + '</p>' +
      '<button class="btn btn-primary" type="submit">Giriş yap</button></form>' +
      '<div class="pd-demo-acc"><b>Demo hesapları (şifre: demo123)</b>' +
      ROLES.map(function (r) { return '<button type="button" data-acc="' + r.id + '">' + esc(r.name) + '</button>'; }).join('') +
      '</div></div></div>';
    var f = document.getElementById('lf');
    f.addEventListener('submit', function (e) { e.preventDefault(); tryLogin(f.lid.value.trim(), f.lpw.value); });
    app.querySelectorAll('[data-acc]').forEach(function (b) {
      b.addEventListener('click', function () { f.lid.value = b.getAttribute('data-acc'); f.lpw.value = 'demo123'; f.lid.focus(); });
    });
    document.getElementById('lid').focus();
  }
  function tryLogin(id, pw) {
    if (!id || !pw) return renderLogin('Kullanıcı ID ve şifre gerekli.');
    var d = load(); var u = null;
    for (var i = 0; i < d.users.length; i++) if (lower(d.users[i].login) === lower(id)) u = d.users[i];
    if (!u || u.pass !== pw) return renderLogin('Kullanıcı ID veya şifre hatalı.');
    if (!u.active) return renderLogin('Bu hesap yönetici tarafından kapatılmış.');
    sessionSet(u.login); chatLog = []; view = null; renderShell();
  }

  // ---------- Kabuk ----------
  function renderShell() {
    current = me();
    if (!current) { sessionSet(null); return renderLogin(); }
    var mods = allowed(current);
    if (!view || mods.indexOf(view) < 0) view = mods[0] || null;
    app.innerHTML =
      '<div class="pd-shell"><aside class="pd-side">' +
      '<a class="logo" href="index.html"><svg class="logo-mark" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#2b3bd6"/><path d="M10 7v18M10 17l9-10M13.5 13.5L21 25" stroke="#fff" stroke-width="3.2" stroke-linecap="round" fill="none"/><circle cx="24.5" cy="9" r="3" fill="#ffd23f"/></svg><span>Panel</span></a>' +
      '<nav class="pd-nav" aria-label="Panel menüsü">' +
      MODULES.filter(function (m) { return mods.indexOf(m.id) >= 0; }).map(function (m) {
        return '<button data-view="' + m.id + '"' + (view === m.id ? ' aria-current="page"' : '') + '>' + esc(m.name) + '</button>';
      }).join('') + '</nav>' +
      '<div class="pd-me"><div><strong>' + esc(current.name) + '</strong>' + esc(roleName(current.role)) + '</div><button id="out">Çıkış</button></div>' +
      '</aside><section class="pd-main" id="main" tabindex="-1"></section></div>';
    app.querySelectorAll('[data-view]').forEach(function (b) {
      b.addEventListener('click', function () { view = b.getAttribute('data-view'); renderShell(); document.getElementById('main').focus(); });
    });
    document.getElementById('out').addEventListener('click', function () { sessionSet(null); chatLog = []; renderLogin(); });
    var main = document.getElementById('main');
    if (!view) { main.innerHTML = '<h1>Henüz yetkiniz yok</h1><p class="pd-sub">Yöneticiniz size bir modül açtığında burada görünecek.</p>'; return; }
    ({ asistan: viewAssistant, belgeler: viewDocs, analiz: viewAnalysis, kullanicilar: viewUsers, yetkiler: viewPerms })[view](main);
  }

  // ---------- Asistan ----------
  var SUGG = ['Mart faturalarını topla ve özet çıkar', 'Eksik belgeleri listele', 'Eksik belgeler için hatırlatma mesajı yaz', 'Üç aylık gider özetini çıkar', 'Sözleşmelerin bitiş tarihlerini göster'];

  function answer(q) {
    var d = load(); var t = lower(q);
    var month = null;
    MONTHS.forEach(function (m) { if (t.indexOf(lower(m)) >= 0) month = m; });
    var missing = d.docs.filter(function (x) { return x.status === 'Eksik'; });
    var invoices = d.docs.filter(function (x) { return x.type === 'Fatura'; });
    function sum(list) { return list.reduce(function (a, x) { return a + (x.amount || 0); }, 0); }
    function li(list, f) { return '<ul>' + list.map(function (x) { return '<li>' + f(x) + '</li>'; }).join('') + '</ul>'; }

    if (t.indexOf('hatırlat') >= 0 || t.indexOf('mesaj') >= 0) {
      if (!missing.length) return 'Eksik belge yok, hatırlatma gerekmiyor.';
      var firms = missing.map(function (x) { return x.firm; }).filter(function (v, i, a) { return a.indexOf(v) === i; });
      return firms.length + ' firma için hatırlatma taslağı hazırladım:\n\n' + firms.map(function (f) {
        var m = missing.filter(function (x) { return x.firm === f; }).map(function (x) { return x.month + ' ' + poss(x.type); }).join(', ');
        return '<strong>' + esc(f) + ':</strong> "Merhaba, ' + esc(m) + ' tarafımıza henüz ulaşmadı. Uygun olduğunuzda iletebilir misiniz? Teşekkürler."';
      }).join('\n\n') + '\n\nOnaylarsanız e-posta veya WhatsApp üzerinden gönderilir (gerçek kurulumda).';
    }
    if (t.indexOf('eksik') >= 0) {
      if (!missing.length) return 'Tüm belgeler tamam, eksik belge yok.';
      return missing.length + ' eksik belge buldum:' + li(missing, function (x) { return esc(x.firm) + ' – ' + esc(x.month) + ' ' + esc(poss(x.type)) + ' (beklenen kaynak: ' + esc(x.source) + ')'; }) + '\nİsterseniz bu firmalara hatırlatma mesajı yazabilirim.';
    }
    if (t.indexOf('sözleşme') >= 0 || t.indexOf('sozlesme') >= 0) {
      var c = d.docs.filter(function (x) { return x.type === 'Sözleşme'; });
      return c.length + ' sözleşme var:' + li(c, function (x) { return esc(x.firm) + ' – bitiş: ' + esc(x.until || 'belirtilmemiş'); });
    }
    if (t.indexOf('fatura') >= 0 && month) {
      var mi = invoices.filter(function (x) { return x.month === month; });
      var ok = mi.filter(function (x) { return x.status === 'Tamam'; });
      var miss = mi.filter(function (x) { return x.status === 'Eksik'; });
      return month + ' ayında ' + mi.length + ' fatura bekleniyordu. ' + ok.length + ' tanesini "' + month + ' Faturaları" klasöründe topladım.' +
        li(ok, function (x) { return esc(x.firm) + ': ' + tl(x.amount); }) +
        'Toplam: <strong>' + tl(sum(ok)) + '</strong>' + (miss.length ? '\nEksik olanlar: ' + esc(miss.map(function (x) { return x.firm; }).join(', ')) + '.' : '\nEksik fatura yok.');
    }
    if (t.indexOf('özet') >= 0 || t.indexOf('ozet') >= 0 || t.indexOf('analiz') >= 0 || t.indexOf('rapor') >= 0 || t.indexOf('gider') >= 0 || t.indexOf('fatura') >= 0) {
      var by = MONTHS.map(function (m) { return [m, sum(invoices.filter(function (x) { return x.month === m; }))]; });
      var last = by[by.length - 1][1], prev = by[by.length - 2][1];
      var ch = prev ? Math.round((last - prev) / prev * 100) : 0;
      var firmTotals = {};
      invoices.forEach(function (x) { firmTotals[x.firm] = (firmTotals[x.firm] || 0) + (x.amount || 0); });
      var top = Object.keys(firmTotals).sort(function (a, b) { return firmTotals[b] - firmTotals[a]; })[0];
      return 'Üç aylık gider özeti (gelen faturalara göre):' + li(by, function (r) { return r[0] + ': ' + tl(r[1]); }) +
        'Mart, şubata göre %' + Math.abs(ch) + (ch >= 0 ? ' arttı.' : ' azaldı.') + ' En çok harcama yapılan firma: <strong>' + esc(top) + '</strong> (' + tl(firmTotals[top]) + ').\n' +
        (missing.length ? 'Not: ' + missing.length + ' fatura eksik olduğu için toplamlar kesin değil.' : '');
    }
    return 'Bu demoda şu işleri yapabiliyorum:' + li(SUGG, esc) + 'Gerçek kurulumda asistan, sizin belgeleriniz ve sistemleriniz üzerinde çalışır.';
  }

  function viewAssistant(main) {
    main.innerHTML = '<h1>Asistan</h1><p class="pd-sub">Yapılacak işi normal bir mesaj gibi yazın. Demo yanıtları örnek belgelerden hesaplanır.</p>' +
      '<div class="pd-box pd-chat"><div class="pd-log" id="log" aria-live="polite"></div>' +
      '<div class="pd-sugg">' + SUGG.map(function (s) { return '<button type="button">' + esc(s) + '</button>'; }).join('') + '</div>' +
      '<form class="pd-send" id="sf"><label class="skip" for="q">Mesajınız</label><textarea id="q" placeholder="Örnek: Mart faturalarını topla ve eksikleri listele"></textarea><button class="btn btn-primary" type="submit">Gönder</button></form></div>';
    var log = document.getElementById('log');
    function draw() {
      if (!chatLog.length) chatLog.push({ who: 'ai', html: 'Merhaba ' + esc(current.name.split(' ')[0]) + '. Bugün hangi işi devretmek istersiniz?' });
      log.innerHTML = chatLog.map(function (m) { return '<div class="bubble ' + (m.who === 'me' ? 'me' : 'ai') + '">' + (m.who === 'ai' ? '<b>Asistan</b>' : '') + m.html + '</div>'; }).join('');
      log.scrollTop = log.scrollHeight;
    }
    function ask(q) {
      if (!q.trim()) return;
      chatLog.push({ who: 'me', html: esc(q) }); draw();
      var typing = document.createElement('div'); typing.className = 'pd-typing'; typing.textContent = 'Asistan çalışıyor…'; log.appendChild(typing);
      setTimeout(function () { chatLog.push({ who: 'ai', html: answer(q) }); draw(); }, 700);
    }
    var sf = document.getElementById('sf');
    sf.addEventListener('submit', function (e) { e.preventDefault(); ask(sf.q.value); sf.q.value = ''; });
    sf.q.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); sf.requestSubmit ? sf.requestSubmit() : sf.dispatchEvent(new Event('submit')); } });
    main.querySelectorAll('.pd-sugg button').forEach(function (b) { b.addEventListener('click', function () { ask(b.textContent); }); });
    draw();
  }

  // ---------- Belgeler ----------
  var docFilter = { q: '', type: '', status: '' };
  function guessType(name) {
    var n = lower(name);
    if (n.indexOf('sözleşme') >= 0 || n.indexOf('sozlesme') >= 0 || n.indexOf('contract') >= 0) return 'Sözleşme';
    if (n.indexOf('irsaliye') >= 0) return 'İrsaliye';
    if (n.indexOf('teklif') >= 0) return 'Teklif';
    return 'Fatura';
  }
  function viewDocs(main) {
    var d = load();
    var types = ['Fatura', 'Sözleşme', 'İrsaliye', 'Teklif'];
    main.innerHTML = '<h1>Belgeler</h1><p class="pd-sub">E-posta, WhatsApp ve klasörlerden toplanan evraklar. Yüklediğiniz dosya, asistan tarafından okunuyormuş gibi işlenir.</p>' +
      '<div class="pd-tools"><label class="skip" for="fq">Ara</label><input id="fq" placeholder="Firma ara" value="' + esc(docFilter.q) + '">' +
      '<label class="skip" for="ft">Tür</label><select id="ft"><option value="">Tüm türler</option>' + types.map(function (t) { return '<option' + (docFilter.type === t ? ' selected' : '') + '>' + t + '</option>'; }).join('') + '</select>' +
      '<label class="skip" for="fs">Durum</label><select id="fs"><option value="">Tüm durumlar</option><option' + (docFilter.status === 'Tamam' ? ' selected' : '') + '>Tamam</option><option' + (docFilter.status === 'Eksik' ? ' selected' : '') + '>Eksik</option></select>' +
      (current.role === 'misafir' ? '' : '<label class="btn btn-ghost" for="up">Belge yükle</label><input id="up" type="file" class="skip" multiple>') + '</div>' +
      '<div class="pd-box pd-scroll"><table class="pd-table"><thead><tr><th>Tür</th><th>Firma</th><th>Ay</th><th>Tutar</th><th>Kaynak</th><th>Durum</th></tr></thead><tbody id="tb"></tbody></table></div>';
    function draw() {
      var list = d.docs.filter(function (x) {
        return (!docFilter.q || lower(x.firm).indexOf(lower(docFilter.q)) >= 0) && (!docFilter.type || x.type === docFilter.type) && (!docFilter.status || x.status === docFilter.status);
      });
      document.getElementById('tb').innerHTML = list.length ? list.map(function (x) {
        var cls = x.status === 'Tamam' ? 'ok' : x.status === 'Eksik' ? 'miss' : 'wait';
        return '<tr><td>' + esc(x.type) + '</td><td>' + esc(x.firm) + '</td><td>' + esc(x.month) + '</td><td>' + tl(x.amount) + '</td><td>' + esc(x.source) + '</td><td><span class="pd-tag ' + cls + '">' + esc(x.status) + '</span></td></tr>';
      }).join('') : '<tr><td colspan="6">Bu filtreye uyan belge yok. Filtreleri temizleyip tekrar deneyin.</td></tr>';
    }
    document.getElementById('fq').addEventListener('input', function (e) { docFilter.q = e.target.value; draw(); });
    document.getElementById('ft').addEventListener('change', function (e) { docFilter.type = e.target.value; draw(); });
    document.getElementById('fs').addEventListener('change', function (e) { docFilter.status = e.target.value; draw(); });
    var up = document.getElementById('up');
    if (up) up.addEventListener('change', function () {
      Array.prototype.forEach.call(up.files, function (file) {
        var doc = { id: 'u' + Date.now() + Math.random().toString(16).slice(2, 6), type: guessType(file.name), firm: file.name.replace(/\.[^.]+$/, ''), month: 'Mart', amount: null, source: 'Yükleme', status: 'Okunuyor' };
        d.docs.unshift(doc); save(); draw();
        setTimeout(function () { doc.status = 'Tamam'; save(); if (view === 'belgeler' && document.getElementById('tb')) draw(); toast(file.name + ' okundu ve ' + doc.type + ' olarak kaydedildi.'); }, 1600);
      });
      up.value = '';
    });
    draw();
  }

  // ---------- Analiz ----------
  function viewAnalysis(main) {
    var d = load();
    var inv = d.docs.filter(function (x) { return x.type === 'Fatura'; });
    var by = MONTHS.map(function (m) { return [m, inv.filter(function (x) { return x.month === m; }).reduce(function (a, x) { return a + (x.amount || 0); }, 0)]; });
    var max = Math.max.apply(null, by.map(function (r) { return r[1]; })) || 1;
    var firms = {};
    inv.forEach(function (x) { firms[x.firm] = (firms[x.firm] || 0) + (x.amount || 0); });
    var fk = Object.keys(firms).filter(function (f) { return firms[f] > 0; }).sort(function (a, b) { return firms[b] - firms[a]; });
    var fmax = firms[fk[0]] || 1;
    var miss = d.docs.filter(function (x) { return x.status === 'Eksik'; }).length;
    main.innerHTML = '<h1>Analiz</h1><p class="pd-sub">Toplanan faturalardan otomatik hesaplanır. Eksik faturalar toplama dahil değildir.</p>' +
      '<div class="pd-kpis">' +
      '<div class="pd-kpi"><small>Toplam belge</small><b>' + d.docs.length + '</b></div>' +
      '<div class="pd-kpi"><small>Eksik belge</small><b>' + miss + '</b></div>' +
      '<div class="pd-kpi"><small>Mart gideri</small><b>' + tl(by[2][1]) + '</b></div>' +
      '<div class="pd-kpi"><small>Aktif kullanıcı</small><b>' + d.users.filter(function (u) { return u.active; }).length + ' / ' + LIMIT + '</b></div></div>' +
      '<div class="pd-two"><div class="pd-box"><h3>Aylık gider</h3><div class="pd-chart" role="img" aria-label="' + esc(by.map(function (r) { return r[0] + ' ' + tl(r[1]); }).join(', ')) + '">' +
      by.map(function (r) { return '<div><span>' + tl(r[1]) + '</span><i style="height:' + Math.round(r[1] / max * 82) + '%"></i><small>' + r[0] + '</small></div>'; }).join('') + '</div></div>' +
      '<div class="pd-box"><h3>Firmalara göre</h3><div class="pd-hbar" style="margin-top:1rem">' +
      fk.map(function (f) { return '<div><span>' + esc(f) + '</span><i style="width:' + Math.max(4, Math.round(firms[f] / fmax * 100)) + '%"></i><small>' + tl(firms[f]) + '</small></div>'; }).join('') + '</div></div></div>';
  }

  // ---------- Kullanıcılar ----------
  function viewUsers(main) {
    var d = load();
    main.innerHTML = '<h1>Kullanıcılar</h1><p class="pd-sub">Panel ' + LIMIT + ' kullanıcıya kadar destekler. Şu an ' + d.users.length + ' kayıtlı kullanıcı var. Yeni kişiler demo şifresiyle (demo123) oluşturulur.</p>' +
      '<form class="pd-form" id="uf"><label>Ad soyad<input name="name" required></label><label>Kullanıcı ID<input name="login" required></label>' +
      '<label>Rol<select name="role">' + ROLES.map(function (r) { return '<option value="' + r.id + '"' + (r.id === 'calisan' ? ' selected' : '') + '>' + esc(r.name) + '</option>'; }).join('') + '</select></label>' +
      '<button class="btn btn-primary" type="submit">Kullanıcı ekle</button></form><p class="pd-err" id="uerr" role="alert"></p>' +
      '<div class="pd-box pd-scroll"><table class="pd-table"><thead><tr><th>Ad soyad</th><th>Kullanıcı ID</th><th>Rol</th><th>Durum</th><th></th></tr></thead><tbody>' +
      d.users.map(function (u, i) {
        var self = u.login === current.login;
        return '<tr><td>' + esc(u.name) + '</td><td>' + esc(u.login) + '</td><td>' + esc(roleName(u.role)) + '</td><td><span class="pd-tag ' + (u.active ? 'ok' : 'off') + '">' + (u.active ? 'Aktif' : 'Kapalı') + '</span></td>' +
          '<td>' + (self ? '<small>Siz</small>' : '<button class="pd-link" data-tg="' + i + '">' + (u.active ? 'Hesabı kapat' : 'Hesabı aç') + '</button>') + '</td></tr>';
      }).join('') + '</tbody></table></div>';
    var uf = document.getElementById('uf');
    uf.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = uf.name.value.trim(), login = uf.login.value.trim(), err = document.getElementById('uerr');
      if (!name || !login) { err.textContent = 'Ad soyad ve kullanıcı ID gerekli.'; return; }
      if (d.users.length >= LIMIT) { err.textContent = LIMIT + ' kullanıcı sınırına ulaşıldı.'; return; }
      if (d.users.some(function (u) { return lower(u.login) === lower(login); })) { err.textContent = 'Bu kullanıcı ID zaten kullanılıyor.'; return; }
      d.users.push({ name: name, login: login, role: uf.role.value, active: true, pass: 'demo123' }); save();
      toast(name + ' eklendi. Giriş: ' + login + ' / demo123'); renderShell();
    });
    main.querySelectorAll('[data-tg]').forEach(function (b) {
      b.addEventListener('click', function () { var u = d.users[+b.getAttribute('data-tg')]; u.active = !u.active; save(); toast(u.name + (u.active ? ' hesabı açıldı.' : ' hesabı kapatıldı.')); renderShell(); });
    });
  }

  // ---------- Yetkiler ----------
  function viewPerms(main) {
    var d = load();
    main.innerHTML = '<h1>Yetkiler</h1><p class="pd-sub">Hangi rolün hangi modülü göreceğini seçin. Değişiklik o roldeki herkes için hemen geçerli olur. Yeni modüller eklendikçe burada yeni sütunlar açılır.</p>' +
      '<div class="pd-box pd-scroll"><table class="pd-table pd-matrix"><thead><tr><th>Rol</th>' + MODULES.map(function (m) { return '<th>' + esc(m.name) + '</th>'; }).join('') + '</tr></thead><tbody>' +
      ROLES.map(function (r) {
        return '<tr><td><b>' + esc(r.name) + '</b></td>' + MODULES.map(function (m) {
          var on = (d.perms[r.id] || []).indexOf(m.id) >= 0;
          var locked = r.id === 'yonetici';
          return '<td><input type="checkbox" aria-label="' + esc(r.name + ' – ' + m.name) + '" data-r="' + r.id + '" data-m="' + m.id + '"' + (on ? ' checked' : '') + (locked ? ' disabled' : '') + '></td>';
        }).join('') + '</tr>';
      }).join('') + '</tbody></table></div><p class="pd-note">Yönetici rolü her zaman tüm yetkilere sahiptir. Denemek için bir yetkiyi açın, çıkış yapıp o rolle giriş yapın.</p>' +
      '<p class="pd-note"><button class="pd-link" id="reset">Demoyu başlangıç hâline döndür</button></p>';
    main.querySelectorAll('input[data-r]').forEach(function (c) {
      c.addEventListener('change', function () {
        var r = c.getAttribute('data-r'), m = c.getAttribute('data-m'), list = d.perms[r] || (d.perms[r] = []);
        var i = list.indexOf(m);
        if (c.checked && i < 0) list.push(m); else if (!c.checked && i >= 0) list.splice(i, 1);
        save(); toast(roleName(r) + ': ' + MODULES.filter(function (x) { return x.id === m; })[0].name + (c.checked ? ' yetkisi açıldı.' : ' yetkisi kapatıldı.'));
      });
    });
    document.getElementById('reset').addEventListener('click', function () { mem = seed(); save(); chatLog = []; toast('Demo sıfırlandı.'); renderShell(); });
  }

  if (me()) renderShell(); else renderLogin();
})();
