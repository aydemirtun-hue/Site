#!/usr/bin/env python3
"""KreatifSan sitesinin HTML sayfalarını üretir."""
import json
import re
import html
import pathlib
import sys

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/site")

BRAND = "KreatifSan"
PHONE_DISPLAY = "0552 731 21 18"
PHONE_TEL = "+905527312118"
WA = "https://wa.me/905527312118?text=" + "Merhaba%20KreatifSan%2C%20bilgi%20almak%20istiyorum."

ICONS = {
    "seo": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="20" cy="20" r="13"/><path d="M30 30l12 12"/><path d="M13 24l5-5 4 3 6-7"/><path d="M24 15h4v4"/></svg>',
    "pazarlama": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 20v8a2 2 0 0 0 2 2h6l14 9V9L14 18H8a2 2 0 0 0-2 2z"/><path d="M14 30l3 10h5l-2-9"/><path d="M35 17a9 9 0 0 1 0 14"/><path d="M40 12a16 16 0 0 1 0 24"/></svg>',
    "sosyal": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="5" width="38" height="38" rx="11"/><circle cx="24" cy="24" r="8"/><circle cx="35" cy="13" r="1.5" fill="currentColor"/></svg>',
    "yazilim": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="8" width="40" height="32" rx="4"/><path d="M4 16h40"/><path d="M19 23l-5 5 5 5"/><path d="M29 23l5 5-5 5"/></svg>',
    "ai": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="10" y="10" width="28" height="28" rx="6"/><path d="M18 4v6M30 4v6M18 38v6M30 38v6M4 18h6M4 30h6M38 18h6M38 30h6"/><path d="M24 17l2.2 4.8L31 24l-4.8 2.2L24 31l-2.2-4.8L17 24l4.8-2.2z"/></svg>',
    "tasarim": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M24 4l14 14-9 21H19L10 18z"/><circle cx="24" cy="22" r="3.5"/><path d="M24 4v14.5"/><path d="M17 44h14"/></svg>',
}
WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.91A9.85 9.85 0 0 0 12.04 2zm5.8 14.03c-.24.68-1.42 1.3-1.96 1.35-.5.05-.98.23-3.3-.69-2.79-1.1-4.55-3.96-4.69-4.14-.13-.18-1.12-1.49-1.12-2.84 0-1.35.71-2.02.96-2.29.25-.27.55-.34.73-.34l.53.01c.17.01.4-.06.62.48.24.56.8 1.94.87 2.08.07.14.11.3.02.48-.09.18-.14.3-.27.46-.14.16-.29.36-.41.48-.14.14-.28.28-.12.56.16.27.71 1.17 1.52 1.9 1.05.93 1.93 1.22 2.21 1.36.27.14.43.11.59-.07.16-.18.68-.79.86-1.07.18-.27.36-.23.61-.14.25.09 1.59.75 1.86.89.27.14.45.2.52.32.07.11.07.66-.17 1.33z"/></svg>'
PHONE_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
SEARCH_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>'
LOGO_MARK = '<svg class="logo-mark" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#2b3bd6"/><path d="M10 7v18M10 17l9-10M13.5 13.5L21 25" stroke="#fff" stroke-width="3.2" stroke-linecap="round" fill="none"/><circle cx="24.5" cy="9" r="3" fill="#ffd23f"/></svg>'


# --- İkonları tek bir sprite dosyasında topla (sayfalar küçülsün) ---
_RAW = dict(ICONS)
_RAW.update({"wa": WA_ICON, "phone": PHONE_ICON, "search": SEARCH_ICON})


def _symbol(name, svg):
    vb = re.search(r'viewBox="([^"]+)"', svg).group(1)
    attrs = " ".join(a for a in re.findall(r'(fill="[^"]+"|stroke="[^"]+"|stroke-width="[^"]+"|stroke-linecap="[^"]+"|stroke-linejoin="[^"]+")', svg.split(">", 1)[0]))
    inner = svg.split(">", 1)[1].rsplit("</svg>", 1)[0]
    return f'<symbol id="{name}" viewBox="{vb}" {attrs}>{inner}</symbol>'


SPRITE = '<svg xmlns="http://www.w3.org/2000/svg">' + "".join(_symbol(k, v) for k, v in _RAW.items()) + "</svg>\n"


def _use(name):
    return f'<svg aria-hidden="true"><use href="assets/icons.svg#{name}"/></svg>'


ICONS = {k: _use(k) for k in ICONS}
WA_ICON, PHONE_ICON, SEARCH_ICON = _use("wa"), _use("phone"), _use("search")

SERVICES = [
    {
        "slug": "yapay-zeka-cozumleri", "icon": "ai", "name": "Yapay Zeka Çözümleri", "custom": True,
        "menu": "Yapay zeka çözümleri",
        "short": "İşinizi yazın, yapay zeka yapsın: evrak toplama asistanı, veri analizi ve yetkili kullanıcı paneli.",
        "title": "Yapay Zeka Çözümleri ve Kurumsal Panel | KreatifSan",
        "desc": "Yapay zeka destekli evrak toplama asistanı, veri analizi ve 200 kullanıcıya kadar ID ve şifreli, görev bazlı yetkili kurumsal panel. Ücretsiz demo isteyin.",
    },
    {
        "slug": "seo", "icon": "seo", "name": "SEO",
        "menu": "SEO hizmetleri",
        "short": "Sitenizi Google'da müşterilerinizin aradığı kelimelerde üst sıralara taşıyoruz.",
        "title": "SEO Hizmetleri | KreatifSan",
        "desc": "Profesyonel SEO hizmetiyle sitenizi Google'da üst sıralara taşıyın. Anahtar kelime analizi, teknik SEO ve içerik optimizasyonu KreatifSan'da.",
        "h1": "Google'da müşterilerinizin bulduğu ilk işletme olun.",
        "lead": "Teknik altyapıdan içeriğe kadar sitenizi arama motorları için düzenliyor, kalıcı ve ölçülebilir bir görünürlük artışı hedefliyoruz.",
        "intro_h": "SEO neden önemli?",
        "intro": [
            "Bir hizmet arayan insanların çoğu işe Google'da arama yaparak başlar ve genellikle ilk sayfadaki sonuçlardan birini seçer. İlk sayfada değilseniz, bu müşteriler rakiplerinize gider.",
            "SEO, reklama para ödemeden bu aramalarda görünmenizi sağlar. Doğru yapıldığında, siz uyurken bile size müşteri getiren kalıcı bir kanal olur.",
        ],
        "offer": [
            ("Anahtar kelime analizi", "Müşterilerinizin gerçekten aradığı kelimeleri ve rakiplerinizin sıralandığı konuları çıkarıyoruz."),
            ("Teknik SEO", "Site hızı, mobil uyum, indekslenme ve site haritası gibi Google'ın baktığı teknik konuları düzeltiyoruz."),
            ("Sayfa içi optimizasyon", "Başlıkları, açıklamaları, görsel alt metinlerini ve sayfa yapısını hedef kelimelere göre düzenliyoruz."),
            ("İçerik üretimi", "Arama niyetine uygun blog yazıları ve hizmet sayfaları hazırlıyoruz."),
            ("Yerel SEO", "Google İşletme Profilinizi düzenleyip haritalarda ve yakınımdaki aramalarında görünmenizi sağlıyoruz."),
            ("Aylık raporlama", "Sıralamaları, ziyaretçi sayısını ve gelen talepleri her ay sade bir raporla paylaşıyoruz."),
        ],
        "faq": [
            ("SEO sonuçları ne zaman görülür?", "Rekabete göre değişir. İlk iyileşmeler genellikle birkaç hafta içinde görülür; kalıcı sonuçlar için 3–6 aylık düzenli çalışma gerekir."),
            ("Google'da birinci sırayı garanti ediyor musunuz?", "Hayır. Sıralamayı Google belirler ve bunu garanti eden birine güvenmemelisiniz. Biz doğru yöntemlerle görünürlüğünüzü artırmayı ve bunu raporlarla göstermeyi taahhüt ediyoruz."),
            ("Wix veya WordPress sitemde SEO yapılabilir mi?", "Evet. Wix, WordPress, Shopify ve özel yazılmış sitelerde çalışıyoruz."),
        ],
    },
    {
        "slug": "dijital-pazarlama", "icon": "pazarlama", "name": "Dijital Pazarlama",
        "menu": "Dijital pazarlama",
        "short": "Google ve sosyal medya reklamlarıyla bütçenizi ölçülebilir satışa dönüştürüyoruz.",
        "title": "Dijital Pazarlama Hizmetleri | KreatifSan",
        "desc": "Google reklamları, sosyal medya ve içerik pazarlamasıyla daha çok müşteriye ulaşın. KreatifSan ile ölçülebilir dijital pazarlama stratejileri.",
        "h1": "Reklam bütçenizi satışa dönüştüren dijital pazarlama.",
        "lead": "Google ve sosyal medya reklamlarını, e-posta ve içerik pazarlamasını tek bir planda birleştiriyor, her harcamanın karşılığını ölçüyoruz.",
        "intro_h": "Doğru kişiye, doğru anda ulaşın",
        "intro": [
            "Dijital pazarlamanın en büyük avantajı ölçülebilir olmasıdır. Kaç kişinin reklamınızı gördüğünü, kaçının tıkladığını ve kaçının müşteriye dönüştüğünü görebilirsiniz.",
            "Biz de bütçenizi tahminle değil verilerle yönetiyoruz: işe yarayan kampanyayı büyütüyor, yaramayanı durduruyoruz.",
        ],
        "offer": [
            ("Google Ads yönetimi", "Arama, görüntülü ve YouTube reklamlarını kuruyor, doğru kelimelere ve bölgelere yönlendiriyoruz."),
            ("Meta reklamları", "Instagram ve Facebook'ta ilgi alanına, konuma ve yaşa göre hedeflenmiş kampanyalar yürütüyoruz."),
            ("Dönüşüm takibi", "Telefon aramalarını, form doldurmaları ve satışları ölçerek hangi reklamın işe yaradığını gösteriyoruz."),
            ("E-posta pazarlaması", "Mevcut müşterilerinize düzenli bültenler ve kampanya e-postaları hazırlıyoruz."),
            ("İçerik pazarlaması", "Markanızı alanında uzman gösteren yazılar, videolar ve rehberler planlıyoruz."),
            ("Strateji ve bütçe planı", "Sektörünüze ve hedeflerinize göre hangi kanala ne kadar bütçe ayrılacağını birlikte belirliyoruz."),
        ],
        "faq": [
            ("Ne kadar reklam bütçesi gerekir?", "Sektöre ve hedefe göre değişir. Küçük bir bütçeyle test etmenizi, işe yarayan kampanyalarda bütçeyi artırmanızı öneriyoruz."),
            ("Reklam hesapları kimin adına açılır?", "Hesaplar sizin adınıza açılır ve sahibi sizsiniz; biz yalnızca yönetici olarak erişiriz."),
            ("Sonuçları nasıl takip edeceğim?", "Her ay harcama, tıklama, gelen talep ve talep başı maliyeti gösteren bir rapor gönderiyoruz."),
        ],
    },
    {
        "slug": "sosyal-medya-yonetimi", "icon": "sosyal", "name": "Sosyal Medya Yönetimi",
        "menu": "Sosyal medya yönetimi",
        "short": "İçerik planından paylaşıma ve reklama kadar hesaplarınızı sizin yerinize yönetiyoruz.",
        "title": "Sosyal Medya Yönetimi | KreatifSan",
        "desc": "Instagram, Facebook ve LinkedIn hesaplarınızı profesyonelce yönetiyoruz. İçerik üretimi, planlama ve reklam yönetimiyle takipçinizi büyütün.",
        "h1": "Düzenli, tutarlı ve konuşulan sosyal medya hesapları.",
        "lead": "İçerik planından paylaşıma, yorum yönetiminden reklamlara kadar sosyal medya hesaplarınızı sizin yerinize yönetiyoruz.",
        "intro_h": "Sosyal medya bir vitrindir",
        "intro": [
            "Müşterileriniz sizi aradığında çoğu zaman önce Instagram hesabınıza bakar. Düzensiz ya da uzun süredir boş kalan bir hesap, güven kaybettirir.",
            "Biz hesaplarınızı markanıza uygun bir dille, düzenli ve planlı şekilde yönetiyor; size de işinize odaklanacak zaman bırakıyoruz.",
        ],
        "offer": [
            ("Aylık içerik planı", "Her ayın paylaşımlarını önceden planlıyor ve onayınıza sunuyoruz."),
            ("Gönderi ve Reels tasarımı", "Markanıza uygun görseller, karuseller ve kısa videolar hazırlıyoruz."),
            ("Metin yazımı", "Dikkat çeken açıklamalar ve doğru hashtag'ler yazıyoruz."),
            ("Topluluk yönetimi", "Yorumları ve mesajları takip ediyor, takipçilerinizle iletişimi canlı tutuyoruz."),
            ("Sosyal medya reklamları", "Paylaşımlarınızı doğru kitleye ulaştırmak için reklam kampanyaları kuruyoruz."),
            ("Performans raporu", "Erişimi, etkileşimi ve takipçi artışını her ay raporluyoruz."),
        ],
        "faq": [
            ("Hangi platformlarda hizmet veriyorsunuz?", "Instagram, Facebook, LinkedIn, TikTok ve YouTube'da hesap yönetimi yapıyoruz."),
            ("Paylaşımları yayınlanmadan önce görebilir miyim?", "Evet. Aylık plan ve tüm içerikler yayından önce onayınıza sunulur."),
            ("Takipçi satın alıyor musunuz?", "Hayır. Satın alınan takipçiler etkileşimi düşürür. Biz gerçek ve ilgili bir kitleyi büyütmeye odaklanıyoruz."),
        ],
    },
    {
        "slug": "kreatif-tasarim", "icon": "tasarim", "name": "Kreatif Tasarım",
        "menu": "Kreatif tasarım",
        "short": "Logo, kurumsal kimlik ve sosyal medya görselleriyle markanızı akılda kalıcı yapıyoruz.",
        "title": "Kreatif Tasarım Hizmetleri | KreatifSan",
        "desc": "Logo, kurumsal kimlik, sosyal medya görselleri ve web arayüz tasarımı. KreatifSan ile markanızı akılda kalıcı tasarımlarla öne çıkarın.",
        "h1": "Akılda kalan bir marka için tasarım.",
        "lead": "Logodan kurumsal kimliğe, sosyal medya görsellerinden basılı materyallere kadar markanızın her yerde aynı ve güçlü görünmesini sağlıyoruz.",
        "intro_h": "İlk izlenim tasarımla başlar",
        "intro": [
            "İnsanlar bir markayı okumadan önce görür. Tutarlı renkler, düzgün bir logo ve özenli görseller, daha tek kelime okunmadan güven verir.",
            "Tasarımlarımızı yalnızca güzel görünsün diye değil, markanızı doğru anlatsın ve işinize yarasın diye hazırlıyoruz.",
        ],
        "offer": [
            ("Logo tasarımı", "Markanızın karakterini yansıtan, her boyutta okunaklı logolar tasarlıyoruz."),
            ("Kurumsal kimlik", "Renk, yazı tipi, kartvizit ve antetli kâğıt gibi tüm kimlik öğelerini bir arada hazırlıyoruz."),
            ("Sosyal medya görselleri", "Paylaşımlarınız için markanıza uygun şablonlar ve kampanya görselleri üretiyoruz."),
            ("Web ve arayüz tasarımı", "Kullanımı kolay, ziyaretçiyi müşteriye dönüştüren web sayfaları ve uygulama ekranları tasarlıyoruz."),
            ("Basılı materyaller", "Broşür, katalog, afiş, menü ve ambalaj tasarımları hazırlıyoruz."),
            ("Marka kılavuzu", "Markanızın nasıl kullanılacağını anlatan sade bir kılavuz teslim ediyoruz."),
        ],
        "faq": [
            ("Kaç farklı logo taslağı görürüm?", "İlk aşamada birkaç farklı yön sunuyor, seçtiğiniz yön üzerinde revizyonlarla ilerliyoruz."),
            ("Tasarım dosyaları bana teslim ediliyor mu?", "Evet. Tüm dosyalar baskı ve dijital kullanım için uygun formatlarda size teslim edilir."),
            ("Mevcut logomu yenileyebilir misiniz?", "Evet. Tanınırlığınızı kaybetmeden logonuzu modernleştirebiliriz."),
        ],
    },
    {
        "slug": "yazilim-cozumleri", "icon": "yazilim", "name": "Yazılım Çözümleri",
        "menu": "Yazılım çözümleri",
        "short": "Kurumsal web siteleri, e-ticaret ve işinize özel yazılımlar geliştiriyoruz.",
        "title": "Yazılım Çözümleri ve Web Geliştirme | KreatifSan",
        "desc": "İşletmenize özel web sitesi, e-ticaret ve yazılım çözümleri. KreatifSan hızlı, güvenli ve kullanıcı dostu dijital ürünler geliştirir.",
        "h1": "İşinize göre tasarlanmış web siteleri ve yazılımlar.",
        "lead": "Kurumsal web sitesinden e-ticarete, randevu sistemlerinden işletmeye özel panellere kadar hızlı, güvenli ve kolay yönetilen çözümler geliştiriyoruz.",
        "intro_h": "Hazır kalıp değil, işinize uygun çözüm",
        "intro": [
            "Her işletmenin çalışma şekli farklıdır. Bu yüzden önce işinizi nasıl yürüttüğünüzü dinliyor, sonra size gerçekten zaman kazandıracak çözümü öneriyoruz.",
            "Geliştirdiğimiz her site ve yazılım mobil uyumlu, hızlı ve sizin kolayca yönetebileceğiniz şekilde teslim edilir.",
        ],
        "offer": [
            ("Kurumsal web sitesi", "Mobil uyumlu, hızlı açılan ve Google'a hazır kurumsal siteler kuruyoruz."),
            ("E-ticaret sitesi", "Ödeme, kargo ve stok takibi hazır online mağazalar kuruyoruz."),
            ("Özel yazılım", "Randevu, teklif, stok ya da müşteri takibi gibi işlerinize özel paneller geliştiriyoruz."),
            ("Entegrasyonlar", "Ödeme sistemleri, WhatsApp, e-fatura ve muhasebe programlarıyla bağlantılar kuruyoruz."),
            ("Bakım ve destek", "Güncellemeleri, yedekleri ve güvenliği düzenli olarak takip ediyoruz."),
            ("Hız ve güvenlik iyileştirme", "Mevcut sitenizi hızlandırıyor, SSL ve güvenlik ayarlarını tamamlıyoruz."),
        ],
        "faq": [
            ("Bir web sitesi ne kadar sürede hazır olur?", "Kurumsal bir site genellikle 2–4 haftada hazır olur; e-ticaret ve özel yazılımlar kapsama göre daha uzun sürer. Başlamadan önce net bir takvim veriyoruz."),
            ("Siteyi sonra kendim güncelleyebilir miyim?", "Evet. Metin ve görselleri kolayca değiştirebileceğiniz bir yönetim paneli kuruyor ve kullanımını gösteriyoruz."),
            ("Alan adı ve hosting işini siz mi hallediyorsunuz?", "İsterseniz alan adı, hosting ve kurumsal e-posta kurulumunu da biz yapıyoruz."),
        ],
    },
]

STEPS = [
    ("Tanışma", "İşletmenizi, hedeflerinizi ve bütçenizi dinliyoruz."),
    ("Analiz ve plan", "Mevcut durumunuzu ve rakiplerinizi inceleyip yazılı bir plan sunuyoruz."),
    ("Uygulama", "Onayladığınız planı adım adım hayata geçiriyoruz."),
    ("Ölçüm ve rapor", "Sonuçları düzenli raporluyor, planı verilere göre iyileştiriyoruz."),
]

WHY = [
    ("Tek ekip, tek muhatap", "SEO, reklam, sosyal medya ve tasarım için ayrı ayrı firmalarla uğraşmazsınız."),
    ("Ölçülebilir sonuç", "Her ay neye ne harcandığını ve karşılığında ne kazanıldığını gösteren sade raporlar."),
    ("Her şey sizin adınıza", "Reklam hesapları, tasarım dosyaları ve alan adlarının sahibi sizsiniz."),
    ("Gerçekçi vaatler", "Garantili birincilik ya da sahte takipçi yok; doğru yöntemlerle kalıcı büyüme."),
]

e = html.escape


def head(title, desc, extra_ld=None):
    ld = ""
    for block in extra_ld or []:
        ld += '<script type="application/ld+json">' + json.dumps(block, ensure_ascii=False) + "</script>\n"
    return f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:locale" content="tr_TR">
<meta name="theme-color" content="#2b3bd6">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
{ld}</head>
<body>
<a class="skip" href="#icerik">İçeriğe geç</a>
"""


def header(current=""):
    def cur(name):
        return ' aria-current="page"' if current == name else ""
    sub = "".join(f'<li><a href="{s["slug"]}.html"{cur(s["slug"])}>{e(s["menu"])}</a></li>' for s in SERVICES)
    return f"""<header class="site-header">
  <nav class="wrap nav" aria-label="Ana menü">
    <a class="logo" href="index.html">{LOGO_MARK}<span>{BRAND}</span></a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="menu">Menü</button>
    <ul class="nav-links" id="menu">
      <li class="has-sub"><button aria-expanded="false">Hizmetler</button><ul class="sub">{sub}</ul></li>
      <li><a href="yapay-zeka-cozumleri.html"{cur("yapay-zeka-cozumleri")}>Yapay Zeka</a></li>
      <li><a href="hakkimizda.html"{cur("hakkimizda")}>Hakkımızda</a></li>
      <li><a href="iletisim.html"{cur("iletisim")}>İletişim</a></li>
      <li class="nav-cta-item"><a class="btn btn-primary nav-cta" href="{WA}" target="_blank" rel="noopener">{WA_ICON}WhatsApp'tan yazın</a></li>
    </ul>
  </nav>
</header>
<main id="icerik">
"""


def contact_list():
    return f"""<ul class="contact-list">
  <li><a href="{WA}" target="_blank" rel="noopener">{WA_ICON}<span>WhatsApp'tan yazın<small>Genellikle aynı gün dönüş yapıyoruz</small></span></a></li>
  <li><a href="tel:{PHONE_TEL}">{PHONE_ICON}<span>{PHONE_DISPLAY}<small>Bizi arayın</small></span></a></li>
</ul>"""


def cta(title="Projenizi konuşalım.", text="Ne yapmak istediğinizi kısaca anlatın; size uygun bir plan ve teklifle dönelim. İlk görüşme ücretsizdir."):
    return f"""<section class="cta" aria-labelledby="cta-baslik">
  <div class="wrap cta-grid">
    <div><h2 id="cta-baslik">{e(title)}</h2><p>{e(text)}</p></div>
    {contact_list()}
  </div>
</section>
"""


def footer():
    svc = "".join(f'<li><a href="{s["slug"]}.html">{e(s["name"])}</a></li>' for s in SERVICES)
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot">
      <div>
        <a class="logo" href="index.html">{LOGO_MARK}<span>{BRAND}</span></a>
        <p>SEO, dijital pazarlama, sosyal medya, tasarım ve yazılım hizmetleri veren dijital pazarlama ajansı.</p>
      </div>
      <div><h4>Hizmetler</h4><ul>{svc}</ul></div>
      <div><h4>Kurumsal</h4><ul>
        <li><a href="hakkimizda.html">Hakkımızda</a></li>
        <li><a href="iletisim.html">İletişim</a></li>
        <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></li>
      </ul></div>
    </div>
    <p class="copy">© <span id="yil">2026</span> {BRAND}. Tüm hakları saklıdır.</p>
  </div>
</footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp'tan yazın">{WA_ICON}</a>
<script src="assets/site.js" defer></script>
</body>
</html>
"""


def steps_section(cls="section"):
    items = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in STEPS)
    return f"""<section class="{cls}" aria-labelledby="surec">
  <div class="wrap">
    <div class="section-head"><h2 id="surec">Nasıl çalışıyoruz?</h2><p>Her proje aynı dört adımla ilerler; her adımda ne yaptığımızı bilirsiniz.</p></div>
    <ol class="steps">{items}</ol>
  </div>
</section>
"""


ORG = {
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "name": BRAND,
    "description": "SEO, dijital pazarlama, sosyal medya yönetimi, kreatif tasarım ve yazılım hizmetleri veren dijital pazarlama ajansı.",
    "telephone": PHONE_TEL,
    "areaServed": "TR",
    "knowsLanguage": "tr",
}


def services_list(items):
    return "".join(
        f"""<li><a href="{s['slug']}.html"><span class="ic">{ICONS[s['icon']]}</span><h3>{e(s['name'])}</h3><p>{e(s['short'])}</p><span class="go">İncele</span></a></li>"""
        for s in items
    )


def why_list():
    return "".join(f"<li><div><strong>{e(a)}</strong><span>{e(b)}</span></div></li>" for a, b in WHY)


def page_index():
    title = "KreatifSan | Dijital Pazarlama, SEO ve Web Tasarım Ajansı"
    desc = "KreatifSan; SEO, sosyal medya yönetimi, web tasarım ve yazılım hizmetleriyle markanızı dijitalde büyüten dijital pazarlama ajansıdır."
    return head(title, desc, [ORG]) + header() + f"""<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <h1>Markanızı dijitalde bulunur hâle getiriyoruz.</h1>
      <p class="lead">{BRAND}; SEO, dijital pazarlama, sosyal medya, tasarım ve yazılımı tek çatı altında toplayan bir dijital pazarlama ajansıdır.</p>
      <div class="actions">
        <a class="btn btn-primary" href="{WA}" target="_blank" rel="noopener">{WA_ICON}WhatsApp'tan yazın</a>
        <a class="btn btn-ghost" href="#hizmetler">Hizmetleri inceleyin</a>
      </div>
    </div>
    <figure class="serp" aria-label="Örnek: bir Google aramasında sitenizin en üste çıkması">
      <div class="serp-bar">{SEARCH_ICON}<span class="serp-query">yakınımdaki en iyi firma</span></div>
      <ol class="serp-list" aria-hidden="true">
        <li class="serp-item pushed"><div class="url">rakipfirma.com</div><div class="t">Rakip Firma | Hizmetlerimiz</div><div class="bars"><i></i><i></i></div></li>
        <li class="serp-item pushed"><div class="url">firmarehberi.com.tr</div><div class="t">En iyi 10 firma listesi</div><div class="bars"><i></i><i></i></div></li>
        <li class="serp-item pushed"><div class="url">digerfirma.net</div><div class="t">Diğer Firma – Ana sayfa</div><div class="bars"><i></i><i></i></div></li>
        <li class="serp-item you"><div class="url">sizinsiteniz.com</div><div class="t">Sizin işletmeniz <span class="serp-badge">1. sıra</span></div><div class="bars"><i></i><i></i></div></li>
      </ol>
      <figcaption class="serp-note">Amacımız basit: müşteriniz aradığında ilk sizi bulsun.</figcaption>
    </figure>
  </div>
</section>

<section class="section section-white" id="hizmetler" aria-labelledby="hizmetler-baslik">
  <div class="wrap">
    <div class="section-head"><h2 id="hizmetler-baslik">Hizmetlerimiz</h2><p>Tek bir işe ya da hepsine birden ihtiyacınız olabilir. Hepsini aynı ekip, aynı plan içinde yürütür.</p></div>
    <ul class="services">{services_list(SERVICES)}</ul>
  </div>
</section>
""" + home_ai_teaser() + f"""
<section class="section" aria-labelledby="neden">
  <div class="wrap split">
    <div><h2 id="neden">Neden {BRAND}?</h2><p class="lead" style="margin-top:1.2rem">Küçük ve orta ölçekli işletmelerin dijitalde büyümesi için sade, şeffaf ve ölçülebilir bir çalışma şekli.</p></div>
    <ul class="checks">{why_list()}</ul>
  </div>
</section>
""" + steps_section("section section-white") + cta() + footer()


def page_service(s):
    offer = "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in s["offer"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in s["faq"])
    intro = "".join(f"<p>{e(p)}</p>" for p in s["intro"])
    others = [o for o in SERVICES if o["slug"] != s["slug"]]
    ld = [
        {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["desc"],
         "provider": {"@type": "ProfessionalService", "name": BRAND, "telephone": PHONE_TEL},
         "areaServed": "TR"},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faq"]]},
    ]
    return head(s["title"], s["desc"], ld) + header(s["slug"]) + f"""<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Anasayfa</a> / <a href="index.html#hizmetler">Hizmetler</a> / {e(s['name'])}</p>
    <div class="page-hero-grid">
      <div>
        <h1>{e(s['h1'])}</h1>
        <p class="lead">{e(s['lead'])}</p>
        <div class="actions">
          <a class="btn btn-primary" href="{WA}" target="_blank" rel="noopener">{WA_ICON}Teklif isteyin</a>
          <a class="btn btn-ghost" href="tel:{PHONE_TEL}">{PHONE_ICON}Arayın</a>
        </div>
      </div>
      <div class="big-ic">{ICONS[s['icon']]}</div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="giris">
  <div class="wrap split">
    <h2 id="giris">{e(s['intro_h'])}</h2>
    <div class="prose">{intro}</div>
  </div>
</section>

<section class="section section-white" aria-labelledby="neler">
  <div class="wrap">
    <div class="section-head"><h2 id="neler">{e(s['name'])} kapsamında neler yapıyoruz?</h2><p>İhtiyacınıza göre hepsini ya da yalnızca gerekenleri seçebilirsiniz.</p></div>
    <div class="offer">{offer}</div>
  </div>
</section>
""" + steps_section() + f"""<section class="section section-white" aria-labelledby="sss">
  <div class="wrap split">
    <h2 id="sss">Sıkça sorulan sorular</h2>
    <div class="faq">{faq}</div>
  </div>
</section>
""" + cta() + f"""<section class="section" aria-labelledby="diger">
  <div class="wrap">
    <div class="section-head"><h2 id="diger">Diğer hizmetlerimiz</h2><p>Birlikte planlandığında daha iyi sonuç veren hizmetler.</p></div>
    <ul class="services">{services_list(others)}</ul>
  </div>
</section>
""" + footer()


def page_about():
    title = "Hakkımızda | KreatifSan Dijital Pazarlama Ajansı"
    desc = "KreatifSan; SEO, sosyal medya, web tasarım ve içerik pazarlamasında uzman ekibiyle markaların dijitalde büyümesine yardımcı olan bir ajanstır."
    return head(title, desc, [ORG]) + header("hakkimizda") + f"""<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Anasayfa</a> / Hakkımızda</p>
    <h1>Yaratıcılığı ve teknolojiyi aynı masada buluşturuyoruz.</h1>
    <p class="lead">{BRAND}, işletmelerin dijital dünyada görünür olması ve büyümesi için çalışan bir dijital pazarlama ajansıdır.</p>
  </div>
</section>

<section class="section" aria-labelledby="biz">
  <div class="wrap split">
    <h2 id="biz">Biz kimiz?</h2>
    <div class="prose">
      <p>SEO, sosyal medya yönetimi, içerik pazarlaması, kreatif tasarım ve yazılım alanlarında uzmanlaşmış bir ekibiz. Bu işleri tek çatı altında topladık, çünkü birbirinden ayrı yürütüldüklerinde markalar hem zaman hem bütçe kaybediyor.</p>
      <p>Bir müşterimizle çalışmaya başladığımızda önce işini anlamaya çalışırız: kime satıyor, müşterileri onu nasıl buluyor, rakipleri ne yapıyor. Planı da bu sorulara verdiğimiz cevaplara göre kurarız.</p>
    </div>
  </div>
</section>

<section class="section section-white" aria-labelledby="misyon">
  <div class="wrap split">
    <h2 id="misyon">Misyonumuz</h2>
    <div class="prose">
      <p>Müşterilerimizin dijital varlıklarını güçlendirmek ve hedef kitlelerine en etkili şekilde ulaşmalarını sağlamak. Bunu yaparken ne yaptığımızı açıkça anlatmayı, sonuçları ölçmeyi ve gerçekçi vaatlerde bulunmayı ilke ediniyoruz.</p>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="ilkeler">
  <div class="wrap split">
    <h2 id="ilkeler">Çalışma ilkelerimiz</h2>
    <ul class="checks">{why_list()}</ul>
  </div>
</section>
""" + cta() + footer()


def page_contact():
    title = "İletişim | KreatifSan"
    desc = "KreatifSan ile iletişime geçin. WhatsApp veya telefonla bize ulaşın; projeniz için ücretsiz ön görüşme yapalım."
    return head(title, desc, [ORG]) + header("iletisim") + f"""<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Anasayfa</a> / İletişim</p>
    <h1>Projenizi konuşalım.</h1>
    <p class="lead">En hızlı yol WhatsApp. Ne yapmak istediğinizi birkaç cümleyle yazın; size uygun bir plan ve teklifle dönelim.</p>
  </div>
</section>
""" + cta("Bize ulaşın", "İlk görüşme ücretsizdir. Mesajlarınıza en kısa sürede dönüş yapıyoruz.") + footer()



# ---------------- Yapay zeka sayfası ve görseller ----------------
AI_WA = "https://wa.me/905527312118?text=" + "Merhaba%20KreatifSan%2C%20yapay%20zeka%20paneli%20i%C3%A7in%20demo%20istiyorum."


def chat_mock(compact=False):
    side = "" if compact else """<aside class="mock-side"><b>Menü</b><span class="on">Asistan</span><span>Belgeler</span><span>Analiz</span><span>Kullanıcılar</span><span>Yetkiler</span></aside>"""
    chart = "" if compact else """<div class="mock-chart" aria-hidden="true"><div class="mock-chart-h"><span>Aylık gider analizi</span><small>Ocak–Mart</small></div><div class="bars-v"><i style="--h:46%"></i><i style="--h:62%"></i><i style="--h:84%"></i><i style="--h:58%"></i><i style="--h:71%"></i><i style="--h:93%"></i></div></div>"""
    return f"""<figure class="mock{' mock-compact' if compact else ''}" aria-label="Örnek: KreatifSan panelinde yapay zeka asistanıyla yapılan bir iş">
  <div class="mock-top"><span class="dots"><i></i><i></i><i></i></span><span class="mock-title">KreatifSan Panel</span><span class="mock-user">Ayşe K. · Muhasebe</span></div>
  <div class="mock-body">{side}<div class="mock-main">
    <div class="bubble me">Mart ayı faturalarını topla, eksik olanları listele ve kısa bir özet çıkar.</div>
    <div class="bubble ai"><b>Asistan</b>34 fatura buldum ve tek klasörde topladım. 3 tedarikçinin faturası eksik; onlara hatırlatma taslağı hazırladım. Toplam gider şubata göre %12 arttı.
      <span class="chips"><span>faturalar-mart.xlsx</span><span>eksik-belgeler.pdf</span><span>ozet-rapor.pdf</span></span></div>
    {chart}
  </div></div>
</figure>"""


ROLES = [
    ("Yönetici", ["✓", "✓", "✓", "✓"]),
    ("Ekip lideri", ["✓", "✓", "✓", "–"]),
    ("Çalışan", ["✓", "✓", "–", "–"]),
    ("Misafir", ["✓", "–", "–", "–"]),
]
PERMS = ["Belgeleri görme", "Asistanı kullanma", "Analiz raporları", "Kullanıcı ve yetki yönetimi"]


def roles_mock():
    head_cells = "".join(f"<th scope=\"col\">{e(p)}</th>" for p in PERMS)
    rows = ""
    for role, vals in ROLES:
        cells = "".join(
            f'<td><span class="{"yes" if v == "✓" else "no"}" aria-label="{"Var" if v == "✓" else "Yok"}">{"✓" if v == "✓" else "–"}</span></td>' for v in vals)
        rows += f'<tr><th scope="row">{e(role)}</th>{cells}</tr>'
    return f"""<div class="roles"><table><caption>Örnek yetki tablosu</caption><thead><tr><th scope="col">Rol</th>{head_cells}</tr></thead><tbody>{rows}</tbody></table></div>"""


AI_FEATURES = [
    ("Yapay zeka destekli evrak asistanı", "E-postalardaki, WhatsApp'taki ve klasörlerdeki faturaları, sözleşmeleri ve formları bulur, okur, adlandırır ve tek yerde toplar. Eksik belgeyi söyler."),
    ("Görsel ve belge okuma", "Fotoğrafı çekilmiş fiş, fatura ya da kimlik gibi belgelerden bilgileri okuyup tabloya aktarır."),
    ("Veri analizi", "Satış, gider ve stok verilerinizi grafik ve kısa özetlerle anlatır; sorunuzu düz Türkçeyle sormanız yeterli."),
    ("Kurumsal kullanıcı paneli", "Ekibiniz panele kendi ID ve şifresiyle girer. 200 kullanıcıya kadar tek panelden yönetilir."),
    ("Görev bazlı yetkilendirme", "Her kişi yalnızca işi için gereken alanı görür. Yeni modüller eklendikçe ilgili kişilere yetki açılır."),
    ("Sistem entegrasyonu", "Paneli kullandığınız e-posta, Excel, muhasebe ve e-fatura sistemlerine bağlıyoruz; veriyi elle taşımazsınız."),
]

INTEGRATIONS = ["E-posta (Gmail, Outlook)", "WhatsApp Business", "Excel ve Google E-Tablolar", "Google Drive ve OneDrive", "Muhasebe programları", "e-Fatura ve e-Arşiv", "CRM ve müşteri listeleri", "Web siteniz ve formlarınız"]

AI_STEPS = [
    ("Demo görüşmesi", "Panelin örnek bir kurulumunu size canlı gösteriyoruz."),
    ("İhtiyaç analizi", "Hangi işlerin yapay zekaya devredileceğini ve kimin neyi göreceğini birlikte belirliyoruz."),
    ("Kurulum ve entegrasyon", "Paneli kuruyor, sistemlerinize bağlıyor, kullanıcıları ve yetkileri tanımlıyoruz."),
    ("Eğitim ve geliştirme", "Ekibinize kullanımını gösteriyor, ihtiyaç doğdukça yeni modüller ve yetkiler ekliyoruz."),
]

AI_FAQ = [
    ("Verilerim güvende mi?", "Panele yalnızca tanımladığınız kullanıcılar kendi ID ve şifreleriyle girer; her kişi sadece yetkisi olan alanı görür. Kurulumda verilerinizin nerede saklanacağını birlikte belirliyoruz."),
    ("Kaç kullanıcıyla kullanabilirim?", "Panel 200 kullanıcıya kadar tasarlanır. Daha fazlası gerekirse kapasiteyi birlikte planlıyoruz."),
    ("Mevcut programlarımla çalışır mı?", "Çoğu durumda evet. E-posta, Excel, muhasebe ve e-fatura gibi yaygın sistemlere bağlanabiliyoruz; demo görüşmesinde sizinkileri tek tek konuşuyoruz."),
    ("Teknik bilgi gerekir mi?", "Hayır. Asistana yapılacak işi normal bir mesaj gibi yazmanız yeterli."),
]


def demo_form():
    return f"""<form class="demo-form" id="demo-form" data-wa="905527312118">
  <div class="field"><label for="d-ad">Adınız</label><input id="d-ad" name="ad" autocomplete="name" required></div>
  <div class="field"><label for="d-firma">Firma</label><input id="d-firma" name="firma" autocomplete="organization" required></div>
  <div class="field"><label for="d-kisi">Yaklaşık kullanıcı sayısı</label><select id="d-kisi" name="kisi"><option>1–10</option><option>11–50</option><option>51–100</option><option>101–200</option></select></div>
  <div class="field field-wide"><label for="d-is">Yapay zekaya devretmek istediğiniz iş</label><textarea id="d-is" name="is" rows="3" placeholder="Örnek: Her ay gelen faturaları toplayıp muhasebeye göndermek"></textarea></div>
  <button class="btn btn-primary" type="submit">{WA_ICON}Demo isteğini WhatsApp'tan gönder</button>
  <p class="form-note">Gönder'e bastığınızda bilgileriniz WhatsApp mesajı olarak hazırlanır; mesajı siz gönderirsiniz.</p>
</form>"""


def page_ai(s):
    feats = "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in AI_FEATURES)
    integ = "".join(f"<li>{e(x)}</li>" for x in INTEGRATIONS)
    steps = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in AI_STEPS)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in AI_FAQ)
    others = [o for o in SERVICES if o["slug"] != s["slug"]]
    ld = [
        {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["desc"],
         "provider": {"@type": "ProfessionalService", "name": BRAND, "telephone": PHONE_TEL}, "areaServed": "TR"},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in AI_FAQ]},
    ]
    return head(s["title"], s["desc"], ld) + header(s["slug"]) + f"""<section class="page-hero ai-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Anasayfa</a> / <a href="index.html#hizmetler">Hizmetler</a> / {e(s['name'])}</p>
    <div class="ai-hero-grid">
      <div>
        <h1>İşinizi yazın, yapay zeka sizin yerinize yapsın.</h1>
        <p class="lead">Evrak toplayan, verinizi analiz eden ve ekibinizin ID ve şifreyle girdiği, herkesin yalnızca kendi yetkisini gördüğü bir kurumsal panel kuruyoruz.</p>
        <div class="actions">
          <a class="btn btn-primary" href="#demo">Ücretsiz demo isteyin</a>
          <a class="btn btn-ghost" href="{AI_WA}" target="_blank" rel="noopener">{WA_ICON}WhatsApp'tan sorun</a>
        </div>
      </div>
      {chat_mock()}
    </div>
  </div>
</section>

<section class="section section-white" aria-labelledby="ai-neler">
  <div class="wrap">
    <div class="section-head"><h2 id="ai-neler">Panelde neler var?</h2><p>Hepsi tek panelde, ihtiyacınıza göre açılan modüller halinde.</p></div>
    <div class="offer">{feats}</div>
  </div>
</section>

<section class="section" aria-labelledby="ai-yetki">
  <div class="wrap split">
    <div><h2 id="ai-yetki">200 kullanıcı, herkes kendi yetkisiyle</h2><p class="lead" style="margin-top:1.2rem">Her çalışan panele kendi ID ve şifresiyle girer. Sistem geliştikçe yeni modüller eklenir ve yalnızca o işi yapan kişilere yetki açılır.</p></div>
    {roles_mock()}
  </div>
</section>

<section class="section section-white" aria-labelledby="ai-entegre">
  <div class="wrap split">
    <h2 id="ai-entegre">Kullandığınız sistemlere bağlanır</h2>
    <div><p class="prose">Paneli sıfırdan bir düzen kurmak için değil, mevcut düzeninizi hızlandırmak için kuruyoruz. Bağlayabildiğimiz sistemlerden bazıları:</p><ul class="tags">{integ}</ul></div>
  </div>
</section>

<section class="section" aria-labelledby="ai-surec">
  <div class="wrap">
    <div class="section-head"><h2 id="ai-surec">Demodan kullanıma</h2><p>Önce görürsünüz, sonra karar verirsiniz.</p></div>
    <ol class="steps">{steps}</ol>
  </div>
</section>

<section class="section demo" id="demo" aria-labelledby="demo-baslik">
  <div class="wrap split">
    <div><h2 id="demo-baslik">Ücretsiz demo isteyin</h2><p class="lead" style="margin-top:1.2rem">Formu doldurun; panelin sizin işinize uyarlanmış bir örneğini canlı gösterelim.</p></div>
    {demo_form()}
  </div>
</section>

<section class="section section-white" aria-labelledby="sss">
  <div class="wrap split">
    <h2 id="sss">Sıkça sorulan sorular</h2>
    <div class="faq">{faq}</div>
  </div>
</section>

<section class="section" aria-labelledby="diger">
  <div class="wrap">
    <div class="section-head"><h2 id="diger">Diğer hizmetlerimiz</h2><p>Birlikte planlandığında daha iyi sonuç veren hizmetler.</p></div>
    <ul class="services">{services_list(others)}</ul>
  </div>
</section>
""" + footer()


def home_ai_teaser():
    return f"""<section class="section ai-band" aria-labelledby="ai-tanitim">
  <div class="wrap split">
    <div>
      <h2 id="ai-tanitim">İşinizi yazın, yapay zeka yapsın.</h2>
      <p class="lead" style="margin-top:1.2rem">Evrak toplayan, veri analiz eden ve 200 kullanıcıya kadar ID ve şifreyle giriş yapılan, görev bazlı yetkili bir panel.</p>
      <div class="actions">
        <a class="btn btn-primary" href="yapay-zeka-cozumleri.html#demo">Ücretsiz demo isteyin</a>
        <a class="btn btn-ghost" href="yapay-zeka-cozumleri.html">Paneli inceleyin</a>
      </div>
    </div>
    {chat_mock(compact=True)}
  </div>
</section>
"""


FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#2b3bd6"/><path d="M10 7v18M10 17l9-10M13.5 13.5L21 25" stroke="#fff" stroke-width="3.2" stroke-linecap="round" fill="none"/><circle cx="24.5" cy="9" r="3" fill="#ffd23f"/></svg>\n'


def main():
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    (OUT / "assets" / "favicon.svg").write_text(FAVICON, encoding="utf-8")
    (OUT / "assets" / "icons.svg").write_text(SPRITE, encoding="utf-8")
    (OUT / "index.html").write_text(page_index(), encoding="utf-8")
    for s in SERVICES:
        page = page_ai(s) if s.get("custom") else page_service(s)
        (OUT / f"{s['slug']}.html").write_text(page, encoding="utf-8")
    (OUT / "hakkimizda.html").write_text(page_about(), encoding="utf-8")
    (OUT / "iletisim.html").write_text(page_contact(), encoding="utf-8")
    print("ok", sorted(p.name for p in OUT.glob("*.html")))


if __name__ == "__main__":
    main()
