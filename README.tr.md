<div align="center">

<img src="docs/banner-tr.svg" alt="OsintHunter" width="100%">

[🇬🇧 English](README.md) · [🇪🇸 Español](README.es.md) · [🇯🇵 日本語](README.ja.md) · **🇹🇷 Türkçe**

<br>

[![Sürümler](https://img.shields.io/badge/GitHub-Releases-ff7a1a?style=for-the-badge&labelColor=0d0a07&logo=github)](https://github.com/berkkivircik/OSINTHunter/releases)
[![Python](https://img.shields.io/badge/Python-3.11+-ff7a1a?style=for-the-badge&labelColor=0d0a07&logo=python&logoColor=ffb066)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-sunucu-ff7a1a?style=for-the-badge&labelColor=0d0a07&logo=fastapi&logoColor=ffb066)](https://fastapi.tiangolo.com/)
[![Lisans](https://img.shields.io/badge/lisans-MIT-ff7a1a?style=for-the-badge&labelColor=0d0a07)](LICENSE)

[![Modüller](https://img.shields.io/badge/mod%C3%BCl-49-ffb066?style=flat-square&labelColor=1c1209)](#-modüller)
[![Siteler](https://img.shields.io/badge/site-400%2B-ffb066?style=flat-square&labelColor=1c1209)](#-modüller)
[![API anahtarları](https://img.shields.io/badge/API_anahtar%C4%B1-iste%C4%9Fe_ba%C4%9Fl%C4%B1-ffb066?style=flat-square&labelColor=1c1209)](#-api-anahtarları)
[![Arayüz dilleri](https://img.shields.io/badge/aray%C3%BCz-EN%20%7C%20ES%20%7C%20TR-ffb066?style=flat-square&labelColor=1c1209)](#-hızlı-kurulum)
[![Yerel](https://img.shields.io/badge/%C3%A7al%C4%B1%C5%9Fma_ortam%C4%B1-yerel-ffb066?style=flat-square&labelColor=1c1209)](#-gizlilik)

**OsintHunter, açık kaynaklardan araştırma yapmak için kullanılan bir masaüstü uygulamasıdır.**
Bir kullanıcı adı, e-posta adresi, telefon numarası, ad, alan adı, IP adresi veya Şili vergi kimlik numarası (RUT) ile araştırmaya başlayabilirsin. Uygulama bulguları bir grafikte ilişkilendirir. Güven puanlarını, haritayı ve zaman çizelgesini inceleyebilir, sonuçları rapor olarak dışa aktarabilirsin.

[**Sürümler**](https://github.com/berkkivircik/OSINTHunter/releases) ·
[**🚀 Hızlı kurulum**](#-hızlı-kurulum) ·
[**🧩 Modüller**](#-modüller) ·
[**📸 Ekran görüntüleri**](#-ekran-görüntüleri)

</div>

---

<div align="center">
<img src="docs/screenshots/en/graph.png" alt="Örnek vakadaki hesaplar ve aralarındaki bağlantılar" width="100%">
<sub><i>Ekran görüntüleri kurgusal bir kişiye ve <code>.example</code> alan adlarına ait örnek bir vakayı gösterir.</i></sub>
</div>

## ✨ Temel özellikler

| Özellik | Kullanım |
|---|---|
| 🕸️ **Etkileşimli grafik** | Her bulgu bir düğüm olarak görünür. Bağlantıları takip edebilir, düğümleri türe, platforma veya kullanıcı adı ailesine göre gruplayabilirsin. |
| 🎯 **Güven puanı** | Ad, fotoğraf, konum ve profiller arası bağlantılardan hesap başına 0–100 arası puan hesaplanır. Puan, aynı adı kullanan kişileri ayırt ederken değerlendirebileceğin bir ipucudur. |
| 🧬 **Kullanıcı adı aileleri** | Uygulama harf yerine rakam kullanımını, yinelenen harfleri ve önekleri dikkate alır. Örneğin `nyxaluna`, `nyxa.lun4` ve `xnyxax` gibi yazımları aynı ailede değerlendirebilir ve diğer olası yazımları arayabilir. |
| 🔁 **Kullanıcı adı doğrulaması** | Bağlantı zaman aşımına uğrarsa sorgu yeniden denenir. LinkedIn oturum açma duvarı gösterirse sonuç **Erişim kısıtlı** olur. Tarayıcıda açtığın profilin durumunu **Elle kontrol et** bölümünden kaydedebilirsin. |
| 🇨🇱 **Şili’ye özgü kaynaklar** | RUT, araç plakası, NIC Chile, InfoProbidad, lobicilik kayıtları, RUT ile şirket arama ve üniversite tezleri. |
| 🗺️ **Harita ve zaman çizelgesi** | Konumları haritaya yerleştirir. Hesap açılışları, Git commit’leri, veri ihlalleri ve arşiv kayıtlarını tarihe göre sıralar. |
| 📄 **Rapor** | Vaka bulgularını HTML veya PDF olarak dışa aktarabilirsin. |
| 🤖 **İsteğe bağlı yapay zekâ** | Yerel Ollama veya OpenAI uyumlu bir sağlayıcı ile vaka özeti ve analiz oluşturabilirsin. |
| ⌨️ **Gezinme** | `Ctrl+K` komut paletini, `?` klavye kısayollarını açar. Taramanın ilerlemesini izleyebilir, taramayı iptal edebilir ve silinen öğeyi geri alabilirsin. |
| 🔒 **Yerel depolama** | Vakalar SQLite veritabanında tutulur. Yerel web sunucusunda DNS rebinding ve CSRF saldırılarına karşı kontroller bulunur. |

## 🆕 v1.2.0 ile gelen yenilikler

- **Türkçe arayüz, rapor ve analiz.** Sağ üstteki menüden **Türkçe**’yi seçebilirsin. Dil tercihi sonraki açılışlarda korunur ve isteğe bağlı yapay zekâ analizine de uygulanır. Dil değiştirirken yazmakta olduğun not ve grafiğin son yerleşimi kaydedilir. Vakaya girdiğin adlar ve notlar özgün hâliyle kalır.
- **Her platform için ayrı sonuç.** Site taraması, olası bir eşleşmeyi uydurma bir kullanıcı adıyla, olası bir yokluğu ise varlığı bilinen bir profille karşılaştırır. Kaynak yeterli kanıt sunmazsa veya kontrol sorguları çelişirse **Kesin sonuç alınamadı** gösterilir. Tarama panelinde **Eşleşme yok**, **Erişim kısıtlı** ve **Yanıt doğrulanamadı** durumlarını ayrı ayrı inceleyebilirsin.
- **Instagram, LinkedIn ve TikTok düzeltmeleri.** Instagram API’si 404 döndürse bile herkese açık profil sayfasında kullanıcı adı tam eşleşiyorsa hesap doğrulanabilir. LinkedIn’in HTTP 999 ile döndürdüğü oturum açma duvarı ve TikTok’un doğrulama sayfası erişim kısıtı olarak tanınır. Profilin durumunu tarayıcıda doğrularsan **Elle kontrol et** bölümünde **Var** veya **Yok** olarak kaydedebilirsin.
- **Bağlantıların ve site kurallarının iyileştirilmesi.** Platforma özel 23 profil kontrolü aynı anda en fazla beş sorgu çalıştırır. Genel tarama, bağlantı zaman aşımı yaşanan siteleri daha az eşzamanlı bağlantıyla yeniden dener. WordPress, DeviantArt, Dribbble ve bazı Mastodon sunucularında yönlendirme kuralları, hata işaretleri veya doğrulamada kullanılan örnek hesaplar düzeltildi.
- **Kurulum, belgeler ve testler.** Kurulum komutları ve sürüm bağlantıları bu depoyu kullanır. README dört dilde okunabilir. Otomatik testler platform yanıtlarını, katalog kurallarını, dil tercihinin saklanmasını ve çeviri şablonlarını kapsar.

### v1.1 sürümündeki değişiklikler

- **Güvenlik ve gizlilik.** DNS rebinding’e karşı `Host` başlığı denetimi, oturuma özel CSRF belirteci, `ai_base_url` doğrulaması ve Windows Kimlik Bilgisi Yöneticisi veya DPAPI ile API anahtarlarını koruma eklendi. Mevcut anahtarlar desteklenen depolama alanına aktarılabilir.
- **Tarama denetimi.** İlerleme çubuğu tahmini kalan süreyi gösterir. **İptal** işlemi o ana kadar elde edilen bulguları korur.
- **Arayüz ve gezinme.** Komut paleti, kısayol penceresi, silme işleminden sonra beş saniyelik geri alma seçeneği, daraltılabilir ayrıntılar, görsel güven göstergesi ve ilk kullanım ekranı eklendi.
- **Performans ve güvenilirlik.** SQLite şemasının sürümlü güncellenmesi, toplu yazma, ilişkili varlıkları araştırırken daha dar sorgular ve `/api/import` için daha sıkı doğrulama eklendi.

## 📸 Ekran görüntüleri

<table>
  <tr>
    <td width="50%"><img src="docs/screenshots/en/confidence.png" alt="Bir hesap için güven puanı ve puanın gerekçeleri"><br><b>Güven puanı</b> · hesabı ilişkilendirmek için kullanılan kanıtlar</td>
    <td width="50%"><img src="docs/screenshots/en/alias.png" alt="Benzer kullanıcı adlarının gruplandırılması"><br><b>Kullanıcı adı aileleri</b> · ortak kökler ve denenen yazımlar</td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/en/bubbles.png" alt="Gruplandırılmış grafik düğümleri"><br><b>Gruplar</b> · grafiği tür, platform veya kullanıcı adı ailesine göre görüntüleme</td>
    <td><img src="docs/screenshots/en/map.png" alt="Konum bulgularının yer aldığı harita"><br><b>Harita</b> · bulguların coğrafi konumları</td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/en/timeline.png" alt="Tarihe göre sıralanmış bulgular"><br><b>Zaman çizelgesi</b> · vakanın kronolojik geçmişi</td>
    <td><img src="docs/screenshots/en/list.png" alt="Vakadaki varlıkların listesi"><br><b>Liste</b> · filtrelenebilen varlık tablosu</td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/en/report.png" alt="HTML ve PDF olarak dışa aktarılabilen rapor"><br><b>Rapor</b> · HTML ve PDF çıktısı</td>
    <td><img src="docs/screenshots/en/spanish.png" alt="İspanyolca arayüz örneği"><br><b>Arayüz dili</b> · İngilizce, İspanyolca veya Türkçe seçimi</td>
  </tr>
</table>

## 🚀 Hızlı kurulum

### Kaynak koddan çalıştırma

Python 3.11 veya daha yeni bir sürüm kullan. Depoyu klonlayıp proje klasörüne geç.

```bash
git clone https://github.com/berkkivircik/OSINTHunter.git
cd OSINTHunter
```

**Windows** üzerinde PowerShell’de çalıştır. Başlatma betiği sanal ortamı oluşturur ve bağımlılıkları kurar.

```powershell
.\start.bat
```

**macOS ve Linux** üzerinde sanal ortamı kurup uygulamayı başlat.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m app
```

Uygulama tarayıcıda `http://127.0.0.1:8787` adresinde açılır. Sağ üstteki dil menüsünden **Türkçe**’yi seçebilirsin.

### Windows için çalıştırılabilir dosya oluşturma

Yayımlanan dosyalara bu deponun [Sürümler sayfasından](https://github.com/berkkivircik/OSINTHunter/releases) ulaşabilirsin. Elindeki kaynak koddan bir Windows uygulaması oluşturmak için proje klasöründe şu komutu çalıştır.

```powershell
.\build_exe.bat
```

Betiğin oluşturduğu dosya `dist\OsintHunter.exe` yolundadır. Çalıştırıldığında veriler yanındaki `data` klasöründe saklanır. İmzasız bir dosya açıldığında Windows SmartScreen uyarı gösterebilir.

## 🧩 Modüller

<details open>
<summary>Girdi türüne göre 49 modül</summary>

| Girdi | Kullanılan kaynaklar ve işlemler |
|---|---|
| 👤 **Kullanıcı adı** | Instagram, TikTok, GitHub ve Reddit gibi platformlarda profil sorgulama, Sherlock kataloğuyla 400’den fazla sitede tarama, alternatif kullanıcı adları, sonuçlanmayan sorguları yeniden deneme, ayrıntılı GitHub incelemesi, Wayback arşivleri, forumlarda geçen adlar ve profil sayfalarını okuma. |
| 📧 **E-posta** | MX kayıtları, Gravatar, XposedOrNot ve HIBP ile veri ihlali sorguları, uygulama kayıtları ve Hunter.io. |
| 📱 **Telefon** | Numara doğrulama, operatör, hat türü, bölge ve Numverify. |
| 🧑 **Kişi** | DuckDuckGo, Bing, Serper ve Brave ile web aramaları, gelişmiş arama sorguları, Wikidata ve akademik yayınlar. |
| 🌐 **Alan adı veya URL** | DNS, RDAP/WHOIS, sertifika şeffaflığı kayıtlarından alt alan adları (crt.sh), web sitesi incelemesi, Wayback, VirusTotal, URLScan ve URLhaus. |
| 🖥️ **IP adresi** | Coğrafi konum, Shodan InternetDB, Shodan, AbuseIPDB ve GreyNoise. |
| 🇨🇱 **Şili kayıtları** | RUT, araç plakası, NIC Chile, InfoProbidad, lobicilik kayıtları ve RUT ile şirket arama. |
| 📎 **Diğer** | Belgelerden ve görsellerden üstveri çıkarma (EXIF/GPS), dosya özetleri, MalwareBazaar, kripto cüzdanları, Discord davetleri ve Flickr konum verileri. |

</details>

## 🔑 API anahtarları

Temel aramalar API anahtarı olmadan çalışır. Ek kaynakları açmak için **Ayarlar ve API anahtarları** bölümünü kullan.

<details>
<summary>13 entegrasyonu görüntüle</summary>

| Hizmet | Kullanım amacı |
|---|---|
| Serper.dev / Brave Search | Google veya Brave üzerinden web araması. |
| GitHub erişim belirteci | Kimliği doğrulanmış API sorguları için daha yüksek istek kotası. |
| Have I Been Pwned | Bir e-posta adresinin geçtiği veri ihlallerini sorgulama. |
| Hunter.io | E-posta adreslerini bulma. |
| Numverify | Telefon numarası doğrulama. |
| Shodan · AbuseIPDB · GreyNoise | IP adresi ve altyapı hakkında bilgi. |
| VirusTotal · URLScan · abuse.ch | Alan adı ve URL itibarını sorgulama. |
| Yapay zekâ sağlayıcısı | Vaka analizi. Yerel Ollama ile API anahtarı gerekmez. |

</details>

## 🔒 Gizlilik

Uygulama kendi cihazında çalışır ve arayüzü yerel adreste sunar. Seçilen modüller, sorgulanan bilgiyi ilgili dış hizmetlere gönderir. Vakalar ve ayarlar `data/` klasöründe saklanır. Bu klasör Git kapsamı dışındadır.

API anahtarları, desteklenen sistemlerde işletim sisteminin kimlik bilgisi deposunda tutulur. Windows’ta alternatif olarak DPAPI kullanılır. İki yöntem de kullanılamıyorsa uygulama anahtarları yerel `settings.json` dosyasında düz metin olarak saklar.

## ⚖️ Sorumlu kullanım

OsintHunter herkese açık kaynakları sorgular. Siber güvenlik araştırması, gazetecilik, kimlik doğrulama, kayıp kişi araştırması ve kendi dijital ayak izini inceleme gibi meşru amaçlarla kullanılır. Kişilerin gizliliğine saygı göster. Aracı taciz veya ısrarlı takip amacıyla kullanma. Bulunduğun yerdeki veri koruma mevzuatına ve hizmetlerin kullanım koşullarına uy. Kötüye kullanımdan kullanıcı sorumludur.

---

<div align="center">

Özgün projeyi <b>letox4</b> geliştirdi. Projeyi yararlı bulduysan GitHub’da yıldız verebilirsin.

<sub>MIT © 2026 letox4</sub>

</div>
