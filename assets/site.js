// KreatifSan — menü ve anasayfa arama sahnesi
(function () {
  var toggle = document.querySelector('.menu-toggle');
  var links = document.querySelector('.nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.textContent = open ? 'Kapat' : 'Menü';
    });
  }

  document.querySelectorAll('.has-sub').forEach(function (item) {
    var btn = item.querySelector('button');
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = item.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  document.addEventListener('click', function () {
    document.querySelectorAll('.has-sub.open').forEach(function (item) {
      item.classList.remove('open');
      item.querySelector('button').setAttribute('aria-expanded', 'false');
    });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') document.dispatchEvent(new Event('click'));
  });

  // Arama sonucu: "sizin siteniz" en alttan en üste çıkar
  var list = document.querySelector('.serp-list');
  if (list) {
    var you = list.querySelector('.you');
    var others = list.querySelectorAll('.pushed');
    if (you && others.length) {
      var gap = parseFloat(getComputedStyle(list).rowGap) || 0;
      var first = others[0].getBoundingClientRect().top;
      var mine = you.getBoundingClientRect().top;
      you.style.setProperty('--climb', (first - mine) + 'px');
      var push = you.getBoundingClientRect().height + gap;
      others.forEach(function (o) { o.style.setProperty('--push', push + 'px'); });
    }
  }

  // Demo formu: bilgileri WhatsApp mesajı olarak hazırlar
  var form = document.getElementById('demo-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = form.elements;
      var text = 'Merhaba KreatifSan, yapay zeka paneli için demo istiyorum.\n' +
        'Ad: ' + f.ad.value + '\nFirma: ' + f.firma.value +
        '\nKullanıcı sayısı: ' + f.kisi.value +
        (f.is.value ? '\nDevretmek istediğim iş: ' + f.is.value : '');
      window.open('https://wa.me/' + form.getAttribute('data-wa') + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
    });
  }

  var y = document.getElementById('yil');
  if (y) y.textContent = new Date().getFullYear();
})();
