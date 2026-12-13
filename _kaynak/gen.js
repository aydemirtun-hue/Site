function build(data, idx) {
  const S = data.S;
  const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&#x27;");
  const jd = o => JSON.stringify(o).replace(/","/g, '", "').replace(/":"/g, '": "').replace(/":\{/g, '": {').replace(/":\[/g, '": [').replace(/\},\{/g, '}, {').replace(/\],"/g, '], "').replace(/\},"/g, '}, "');
  const PHONE = "+905527312118";
  const WA = "https://wa.me/905527312118?text=Merhaba%20KreatifSan%2C%20bilgi%20almak%20istiyorum.";
  const ico = n => '<svg aria-hidden="true"><use href="assets/icons.svg#' + n + '"/></svg>';
  const cut = (a, b) => { const i = idx.indexOf(a); const j = idx.indexOf(b, i); if (i < 0 || j < 0) throw new Error("template: " + a); return idx.slice(i, j); };
  const headerTpl = cut('<a class="skip"', '<section class="hero">');
  const steps = cut('<section class="section section-white" aria-labelledby="surec">', '<section class="cta"').replace('class="section section-white"', 'class="section"');
  const footer = idx.slice(idx.indexOf("</main>"));
  const ctaDefault = cut('<section class="cta"', "</main>");
  const ctaWith = (t, p) => ctaDefault.replace('<h2 id="cta-baslik">Projenizi konuşalım.</h2>', '<h2 id="cta-baslik">' + esc(t) + "</h2>").replace(/<p>Ne yapmak[^<]*<\/p>/, "<p>" + esc(p) + "</p>");
  const ORG = { "@context": "https://schema.org", "@type": "ProfessionalService", "name": "KreatifSan", "description": "SEO, dijital pazarlama, sosyal medya yönetimi, kreatif tasarım ve yazılım hizmetleri veren dijital pazarlama ajansı.", "telephone": PHONE, "areaServed": "TR", "knowsLanguage": "tr" };
  const headTop = idx.slice(0, idx.indexOf("<title>"));
  const headMid = idx.slice(idx.indexOf('<meta property="og:locale"'), idx.indexOf('<script type="application/ld+json">'));
  const head = (title, desc, lds) => headTop + "<title>" + esc(title) + '</title><meta name="description" content="' + esc(desc) + '"><meta property="og:type" content="website"><meta property="og:title" content="' + esc(title) + '"><meta property="og:description" content="' + esc(desc) + '">' + headMid + lds.map(o => '<script type="application/ld+json">' + jd(o) + "</script>").join("") + "</head><body>";
  const header = cur => {
    let h = headerTpl;
    if (cur) h = h.split('<a href="' + cur + '.html">').join('<a href="' + cur + '.html" aria-current="page">');
    return h;
  };
  const svcList = items => items.map(s => '<li><a href="' + s.slug + '.html"><span class="ic">' + ico(s.icon) + "</span><h3>" + esc(s.name) + "</h3><p>" + esc(s.short) + '</p><span class="go">İncele</span></a></li>').join("");
  const WHY = cut('<ul class="checks">', "</ul></div></section>") + "</ul>";
  const crumbs = rest => '<p class="crumbs"><a href="index.html">Anasayfa</a> / ' + rest + "</p>";
  const out = [];

  for (const s of S) {
    if (s.custom) continue;
    const lds = [
      { "@context": "https://schema.org", "@type": "Service", "name": s.name, "description": s.desc, "provider": { "@type": "ProfessionalService", "name": "KreatifSan", "telephone": PHONE }, "areaServed": "TR" },
      { "@context": "https://schema.org", "@type": "FAQPage", "mainEntity": s.faq.map(([q, a]) => ({ "@type": "Question", "name": q, "acceptedAnswer": { "@type": "Answer", "text": a } })) }
    ];
    const html = head(s.title, s.desc, lds) + header(s.slug) +
      '<section class="page-hero"><div class="wrap">' + crumbs('<a href="index.html#hizmetler">Hizmetler</a> / ' + esc(s.name)) +
      '<div class="page-hero-grid"><div><h1>' + esc(s.h1) + '</h1><p class="lead">' + esc(s.lead) + '</p><div class="actions"><a class="btn btn-primary" href="' + WA + '" target="_blank" rel="noopener">' + ico("wa") + 'Teklif isteyin</a><a class="btn btn-ghost" href="tel:' + PHONE + '">' + ico("phone") + 'Arayın</a></div></div><div class="big-ic">' + ico(s.icon) + "</div></div></div></section>" +
      '<section class="section" aria-labelledby="giris"><div class="wrap split"><h2 id="giris">' + esc(s.intro_h) + '</h2><div class="prose">' + s.intro.map(p => "<p>" + esc(p) + "</p>").join("") + "</div></div></section>" +
      '<section class="section section-white" aria-labelledby="neler"><div class="wrap"><div class="section-head"><h2 id="neler">' + esc(s.name) + ' kapsamında neler yapıyoruz?</h2><p>İhtiyacınıza göre hepsini ya da yalnızca gerekenleri seçebilirsiniz.</p></div><div class="offer">' + s.offer.map(([a, b]) => "<div><h3>" + esc(a) + "</h3><p>" + esc(b) + "</p></div>").join("") + "</div></div></section>" +
      steps +
      '<section class="section section-white" aria-labelledby="sss"><div class="wrap split"><h2 id="sss">Sıkça sorulan sorular</h2><div class="faq">' + s.faq.map(([q, a]) => "<details><summary>" + esc(q) + "</summary><p>" + esc(a) + "</p></details>").join("") + "</div></div></section>" +
      ctaDefault +
      '<section class="section" aria-labelledby="diger"><div class="wrap"><div class="section-head"><h2 id="diger">Diğer hizmetlerimiz</h2><p>Birlikte planlandığında daha iyi sonuç veren hizmetler.</p></div><ul class="services">' + svcList(S.filter(o => o.slug !== s.slug)) + "</ul></div></section>" +
      footer;
    out.push({ path: s.slug + ".html", content: html });
  }

  const about = head("Hakkımızda | KreatifSan Dijital Pazarlama Ajansı", "KreatifSan; SEO, sosyal medya, web tasarım ve içerik pazarlamasında uzman ekibiyle markaların dijitalde büyümesine yardımcı olan bir ajanstır.", [ORG]) + header("hakkimizda") +
    '<section class="page-hero"><div class="wrap">' + crumbs("Hakkımızda") + '<h1>Yaratıcılığı ve teknolojiyi aynı masada buluşturuyoruz.</h1><p class="lead">KreatifSan, işletmelerin dijital dünyada görünür olması ve büyümesi için çalışan bir dijital pazarlama ajansıdır.</p></div></section>' +
    '<section class="section" aria-labelledby="biz"><div class="wrap split"><h2 id="biz">Biz kimiz?</h2><div class="prose"><p>SEO, sosyal medya yönetimi, içerik pazarlaması, kreatif tasarım ve yazılım alanlarında uzmanlaşmış bir ekibiz. Bu işleri tek çatı altında topladık, çünkü birbirinden ayrı yürütüldüklerinde markalar hem zaman hem bütçe kaybediyor.</p><p>Bir müşterimizle çalışmaya başladığımızda önce işini anlamaya çalışırız: kime satıyor, müşterileri onu nasıl buluyor, rakipleri ne yapıyor. Planı da bu sorulara verdiğimiz cevaplara göre kurarız.</p></div></div></section>' +
    '<section class="section section-white" aria-labelledby="misyon"><div class="wrap split"><h2 id="misyon">Misyonumuz</h2><div class="prose"><p>Müşterilerimizin dijital varlıklarını güçlendirmek ve hedef kitlelerine en etkili şekilde ulaşmalarını sağlamak. Bunu yaparken ne yaptığımızı açıkça anlatmayı, sonuçları ölçmeyi ve gerçekçi vaatlerde bulunmayı ilke ediniyoruz.</p></div></div></section>' +
    '<section class="section" aria-labelledby="ilkeler"><div class="wrap split"><h2 id="ilkeler">Çalışma ilkelerimiz</h2>' + WHY + "</div></section>" +
    ctaDefault + footer;
  out.push({ path: "hakkimizda.html", content: about });

  const contact = head("İletişim | KreatifSan", "KreatifSan ile iletişime geçin. WhatsApp veya telefonla bize ulaşın; projeniz için ücretsiz ön görüşme yapalım.", [ORG]) + header("iletisim") +
    '<section class="page-hero"><div class="wrap">' + crumbs("İletişim") + '<h1>Projenizi konuşalım.</h1><p class="lead">En hızlı yol WhatsApp. Ne yapmak istediğinizi birkaç cümleyle yazın; size uygun bir plan ve teklifle dönelim.</p></div></section>' +
    ctaWith("Bize ulaşın", "İlk görüşme ücretsizdir. Mesajlarınıza en kısa sürede dönüş yapıyoruz.") + footer;
  out.push({ path: "iletisim.html", content: contact });
  return out;
}
if (typeof module !== "undefined") module.exports = build;
