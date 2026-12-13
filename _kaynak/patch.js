function patchIndex(oldIdx, teaser) {
  const must = (s, a) => { if (s.indexOf(a) < 0) throw new Error("missing: " + a); };
  let t = oldIdx;
  [ '<ul class="sub">', '<li><a href="hakkimizda.html">Hakkımızda</a></li>', '<h4>Hizmetler</h4><ul>', '<ul class="services">', '<section class="section" aria-labelledby="neden">' ].forEach(a => must(t, a));
  t = t.replace('<ul class="sub">', '<ul class="sub"><li><a href="yapay-zeka-cozumleri.html">Yapay zeka çözümleri</a></li>');
  t = t.replace('<li><a href="hakkimizda.html">Hakkımızda</a></li>', '<li><a href="yapay-zeka-cozumleri.html">Yapay Zeka</a></li><li><a href="hakkimizda.html">Hakkımızda</a></li>');
  t = t.replace('<h4>Hizmetler</h4><ul>', '<h4>Hizmetler</h4><ul><li><a href="yapay-zeka-cozumleri.html">Yapay Zeka Çözümleri</a></li>');
  t = t.replace('<ul class="services">', '<ul class="services"><li><a href="yapay-zeka-cozumleri.html"><span class="ic"><svg aria-hidden="true"><use href="assets/icons.svg#ai"/></svg></span><h3>Yapay Zeka Çözümleri</h3><p>İşinizi yazın, yapay zeka yapsın: evrak toplama asistanı, veri analizi ve yetkili kullanıcı paneli.</p><span class="go">İncele</span></a></li>');
  t = t.replace('<section class="section" aria-labelledby="neden">', teaser + '<section class="section" aria-labelledby="neden">');
  return t;
}
if (typeof module !== "undefined") module.exports = patchIndex;
