# Kullanıcı adı kaynakları denetimi

3 Aralık 2026 tarihinde 64 alan adı, herkese açık bir kullanıcı adı veya kimlik numarasının doğrudan bir profil adresine çevrilip çevrilemediğini belirlemek için incelendi. Uygun kaynaklarda oturumsuz GET ile platform, proje veya marka hesabı ve uydurma bir kontrol karşılaştırıldı. HTTP durumu, yönlendirme hedefi ve yanıtta kimliği doğrulayan alanlar birlikte değerlendirildi. Giriş duvarı, erişim engeli, bağlantı hatası ve 200 dönen genel uygulama sayfaları belirsiz sayıldı. Canlı istekle doğrulanamayan biçimler için resmi belgeler ve indekslenmiş sayfalar ayrı kanıt olarak belirtildi.

Başlangıç kapsamındaki **yerel** paketle gelen `sites.json` girdisini, **Sherlock** çalışma alanındaki önbelleği, **özel** `PROFILE_CHECKS` denetimini ve **manuel** özel denetim sonuçsuz kalınca bağlantı gösteren listeyi ifade eder. **Takma alan adı** başka bir satırdaki hizmete yönlenen veya o hizmetin marka alanı olan adresi ifade eder. Sherlock kapsamı, girdinin canlı denetimden geçtiği anlamına gelmez.

Paket kataloğu 31 kaynaktan 58'e çıktı. Eklenen 27 girdinin 20'si daha önce yalnızca Sherlock kataloğundaydı. Diğer yedisi Friendica Community Forum, LINE Official Account, OK.ru, OnlyFans, Tinder, Xanga ve XING. Elle inceleme bağlantıları, kullanıcı profili doğrulayana kadar araştırma grafiğine hesap eklemez. OnlyFans bağlantısı yalnızca NSFW kaynakları etkinleştirildiğinde görünür.

Canlı kontrollerde kullanılan açık örnekler arasında `clubhouse.com/@clubhouse`, `giphy.com/disney`, `forum.friendi.ca/profile/helpers`, `page.line.me/linedevelopers`, `vimeo.com/staff` ve `www.youtube.com/@대한민국정부` vardı. Vimeo'da `/about` da 200 verdiği için denetim profil metaverisini arar. Pinterest'te kontrol hesabı için oEmbed yanıtının sorgulanan adresi açıkça bulunamadı olarak bildirmesi gerekir.

| Alan adı | Profil adresi, kimlik türü ve sınırlar | Başlangıç kapsamı | Güncel uygulama |
| --- | --- | --- | --- |
| `4chan.org` | Kayıtlı kullanıcı adı veya profil rotası yok. Resmi SSS, tripcode’un gönderi düzeyinde bir işaret olduğunu açıklıyor. | Yok | Profil taraması yok |
| `ask.fm` | Eski `ask.fm/{ad}` biçimi. Hizmet 1 Aralık 2024’te kapandı. Canlı istekte DNS çözümlenmedi. | Yok | Profil taraması yok |
| `blind.com` | İstenen alan adı zaman aşımına uğradı. TeamBlind, `teamblind.com` üzerinde. `/company/{şirket}` işveren sayfası canlı doğrulandı. Alter profilleri web’de gezilebiliyor, ancak kullanıcı adından türetilebilen genel bir URL doğrulanmadı. | Yok | Profil taraması yok |
| `blueskyweb.xyz` | Kök adres Bluesky ürün sayfasına yönleniyor. Bu alan adındaki `/profile/` denemesi 404. Profil adresi `bsky.app` üzerinde. | Takma alan adı | `bsky.app` üzerinden |
| `bsky.app` | `/profile/{tam-handle}`. Kısa kullanıcı adı için mevcut denetim `.bsky.social` ekliyor. Canlı resmi API geçerli profilde tam handle ile 200, kontrolde 400 `Profile not found` verdi. HTML kontrolü iki tarafta da 200. | Özel, Sherlock | Özel denetim |
| `bumble.com` | Resmi belgelerde isteğe bağlı Bumble Handles ve uygulamanın oluşturduğu paylaşım bağlantıları var. Özellik doğrulanmış ABD iOS üyeleriyle sınırlı. Canlı `/@{ad}` denemeleri aynı açılış sayfasına yönlendi. | Yok | Profil taraması yok |
| `clubhouse.com` | `www.clubhouse.com/@{ad}`. Canlı marka profili 200, kontrol 404. Özel profil ayarları erişimi sınırlayabilir. | Sherlock | Otomatik |
| `couchsurfing.com` | `www.couchsurfing.com/c/users/{ad}`. Eski `/people/{ad}` rotası geçerli marka hesabını yeni adrese yönlendirdi. Yeni adres 200/404, eski kontrol 410 verdi. | Sherlock, eski rota | Otomatik |
| `deviantart.com` | `www.deviantart.com/{ad}`. Canlı resmi ekip profili 200, kontrol 404. Kök düzeydeki diğer sayfaları ayırmak için profil kimliği yararlı. | Sherlock, yerel durum kodu düzeltmesi | Otomatik |
| `discord.com` | Kullanıcı adı uygulama içinde bağlantı kurmaya yarıyor. `/users/{sayısal-id}` kullanıcı adına çevrilebilir bir açık profil adresi olarak doğrulanmadı. Sherlock girdisi POST ile kullanıcı adı uygunluğu ölçüyor. | Sherlock, profil dışı kontrol | Profil taraması yok |
| `fandom.com` | `www.fandom.com/u/{ad}` uygulamanın normal HTTP istemcisinde profil başlığıyla 200, kontrolde 404 verdi. Ayrı canlı denemeler 403 erişim engeline takıldı. `{wiki}.fandom.com/wiki/User:{ad}` wiki kapsamına bağlı ve canlı ayrım doğrulanmadı. | Sherlock, ayrıca Code Snippets wiki girdisi | Otomatik |
| `flickr.com` | `www.flickr.com/people/{özel-ad-veya-NSID}/`. NSID, `@` içeren Flickr kimliğidir. Uygulamanın kullanıcı adı taraması özel ad biçimini kabul eder. Canlı marka profili 200, kontrol 404. | Yerel, Sherlock | Otomatik |
| `flipboard.com` | `/@{ad}`. Resmi biçim ve canlı 200/404 doğrulandı. Marka adresi küçük harfe yönlendi. | Sherlock | Otomatik |
| `foursquare.com` | Eski `/user/{ad}` City Guide adresi ve kontrol 404. Swarm’da denenen sayısal ve takma adlı profil yolları da 404. Paylaşılan check-in adresleri ayrı içerik bağlantıları. | Yok | Profil taraması yok |
| `friendica.social` | İstenen sunucuda kök, profil ve WebFinger bağlantıları reddedildi. Ayrı `forum.friendi.ca` sunucusunda `/profile/{ad}` ve `acct:{ad}@forum.friendi.ca` WebFinger 200/404 verdi. Kimlik sunucuya bağlı. | Yok | Yalnız `forum.friendi.ca` otomatik |
| `giphy.com` | `/{kanal}`. Canlı marka kanalı 200, kontrol `/explore/{ad}` aramasına 200 yönlendi. Yönlendirme ve kanal kimliği ayrımı gerekli. | Sherlock | Otomatik |
| `goodreads.com` | `www.goodreads.com/{takma-ad}` geçerli hesapta `/user/show/{sayısal-id}-{slug}` adresine yönlendi. Kontrol 404. Kök düzeyindeki içerik ve kayıt sayfaları da 200 verebiliyor. | Sherlock | Otomatik |
| `houseparty.com` | Eski `/add/{ad}` yolu. Kök ve deneme yolları DNS hatası verdi. Hizmet 2021’de kapandı. | Yok | Profil taraması yok |
| `imgur.com` | `/user/{ad}` HTML kabuğu iki tarafta da 200. Mevcut hesap API’si, tam kullanıcı adıyla 200 ve kontrolde 404 verdi. | Yerel, Sherlock | Otomatik |
| `instagram.com` | `www.instagram.com/{ad}/`. Canlı marka profili kimlik içeren başlıkla 200, kontrol genel başlıkla 200 döndü. | Özel, manuel, Sherlock | Özel denetim |
| `kakaotalk.com` | Kök adres Kakao’nun ürün sayfasına yönleniyor. KakaoTalk Channel, kişisel KakaoTalk kullanıcı adından ayrı bir iş kanalı kimliği kullanıyor. | Yok | Profil taraması yok |
| `kick.com` | `/{kanal}` ve `/api/v2/channels/{kanal}`. Canlı marka kanalında sayfa ve tam `slug` içeren JSON 200, kontroller 404. | Sherlock | Otomatik |
| `kik.com` | `kik.me/{ad}` adı aktaran bağlantı. Canlı mevcut ve uydurma adlar aynı genel 200 sayfayı verdi. Resmi Kik Code uygulama içi keşif sağlıyor. | Sherlock, eski `ws2.kik.com` denemesi | Profil taraması yok |
| `letterboxd.com` | `/{ad}/`. Kurumsal profil açık web indeksinde görüldü. Canlı olumlu ve olumsuz istekler 403 erişim engeline takıldı. | Yerel, Sherlock | Otomatik |
| `line.me` | `/R/ti/p/%40{resmi-hesap-id}`. Bu bağlantı `page.line.me/{id}` resmi profilini açtı. Marka hesabı 200, kontrol 404. Bu biçim LINE Official Account kimliği için. | Yok | Otomatik |
| `linkedin.com` | `www.linkedin.com/in/{slug}`. Açık bir örnek 200 döndü. İkinci geçerli örnek ve kontrol aynı 999 erişim duvarına takıldı. | Sherlock | Otomatik |
| `momo.com` | İstenen alan adı otomotiv markasına ait. Sosyal MOMO, `immomo.com` kullanıyor. Kişisel kullanıcı adıyla açık profil adresi doğrulanmadı. | Yok | Profil taraması yok |
| `myspace.com` | `/{ad}`. Canlı grup profili 200, kontrol 404. | Sherlock | Otomatik |
| `nextdoor.com` | `/pages/{işletme-slug}` canlı işletme sayfasında 200, kontrolde 404. Komşu üyeliği ayrı kimlik ve görünürlük kurallarına bağlı. Kullanıcı adıyla açık üye profili doğrulanmadı. | Yok | Profil taraması yok |
| `ok.ru` | `/{takma-ad}` canlı yönetici hesabında açıldı ve HTML içinde `/profile/{sayısal-id}` adresini kanonik olarak bildirdi. Kontrol 404. Marka grubunun kanonik adresi `/group/{sayısal-id}` oldu. | Yok | Otomatik |
| `onlyfans.com` | `/{üretici-slug}` biçimi yayıncının kendi kamuya açık bağlantılarında ve resmi OFTV’nin `of.com/{üretici-slug}` bağlantılarında görüldü. Doğrudan ağ istekleri tamamlanmadı. Canlı olumlu ve olumsuz yanıt ayrımı doğrulanmadı. | Yok | Elle inceleme, NSFW ayarıyla |
| `patreon.com` | Kök `/{üretici-slug}` ve `/c/{üretici-slug}` canlı örnekte `/cw/{üretici-slug}` adresine yönlendi. İki kontrol de 404. | Sherlock | Otomatik |
| `periscope.tv` | Eski `/{ad}/` rotası. Canlı bağlantı sıfırlandı, yayın hizmeti 2021’de kapandı. | Sherlock, eski servis | Profil taraması yok |
| `pinterest.com` | `www.pinterest.com/{ad}/`. HTML iki tarafta da 200 verdi. Mevcut oEmbed geçerli profilde 200, kontrolde URL bulunamadığını belirten 400 verdi. | Sherlock | Otomatik |
| `pixelfed.org` | Yazılım projesinin alan adı. Ayrı `pixelfed.social/{ad}/` sunucusunda proje hesabı 200 ve kontrol 404. Kimlik sunucuya bağlı. | Sherlock, `pixelfed.social` girdisi | Yalnız `pixelfed.social` otomatik |
| `reddit.com` | `www.reddit.com/user/{ad}/`. Resmi profil web indeksinde görüldü. İki canlı sayfa isteği 403 verdi. | Özel, manuel, Sherlock | Özel denetim |
| `slack.com` | `{çalışma-alanı}.slack.com` çalışma alanı adresi. Canlı aday 403, kontrol 404. Üye profili çalışma alanı ve Slack üye kimliğine bağlı. | Sherlock, çalışma alanı girdisi | Profil taraması yok |
| `snapchat.com` | `www.snapchat.com/@{ad}`. Eski `/add/{ad}` canlı marka profilini bu adrese yönlendirdi. Kontrol 404. Yerel eski doğrulama ifadesi geçerli üç karakterli örneği eliyor. | Yerel, Sherlock | Otomatik |
| `soundcloud.com` | `/{slug}`. Canlı marka profili 200 ve kontrol 404. | Yerel, Sherlock | Otomatik |
| `speak.social` | Ana sayfa ve uydurma profil yolu aynı uygulama kabuğunu 200 ile verdi. Herkese açık profil rotası doğrulanmadı. | Yok | Profil taraması yok |
| `spotify.com` | `open.spotify.com/user/{hesap-id}`. Bir istemcide marka profili 200 ve kontrol 404 verdi. Uygulamanın kendi istemcisinde ikisi de aynı 200 web oynatıcısını açtı. Kimlik modern hesaplarda tahmin edilemeyen hizmet kimliği olabilir. | Sherlock | Elle inceleme |
| `steamcommunity.com` | `/id/{takma-ad}/` veya `/profiles/{SteamID64}/`. Kullanıcının XML denetimi geçerli ve geçersiz sonuçta 200 dönüyor. XML’deki profil ve hata içerikleri ayrılabiliyor. `/groups/` ayrı bir varlık türü. | Özel, Sherlock kullanıcı ve grup | Takma ad için özel denetim |
| `strava.com` | `/athletes/{sayısal-id}` ya da bazı profillerde takma ad. Geçerli sayısal örnek giriş duvarıyla 200, kontrol 404. Bir sporcu takma adı `/pros/` adresine yönlendi. | Sherlock | Elle inceleme |
| `stumbleupon.com` | Kök sayfa Mix’e bağlantı veriyor. Eski `/stumbler/{ad}` biçiminde marka adı ve kontrol 404. Hizmet kapatıldı. | Yok | Profil taraması yok |
| `telegram.org` | Ürün alan adı. Profiller için `t.me/{ad}` kullanılıyor. Aynı biçim kişi, grup, kanal veya bota ait olabilir. Genel 200 sayfası tek başına profil kanıtı değil. | Takma alan adı, Telegram özel ve Sherlock | `t.me` üzerinden otomatik |
| `threads.net` | Güncel rota `threads.com/@{ad}`. `.net` ve `.com` denemelerinde resmi ad ve kontrol aynı `.com/login` sayfasına yönlendi. | Sherlock, eski `.net` alan adı | Elle inceleme |
| `tiktok.com` | `www.tiktok.com/@{ad}`. Canlı HTML iki tarafta da 200 ve başlıksızdı. Resmi oEmbed olumlu örnekte tam yazar adresiyle 200, kontrolde genel 400 verdi. Genel 400 özel veya kısıtlı bir profili dışlamaz. | Özel, manuel, Sherlock | Özel denetim |
| `tinder.com` | `/@{slug}` biçimi. Canlı olumlu yanıt eşleşen profil metaverisiyle 200, kontrol genel ana sayfayla 200 verdi. | Yok | Elle inceleme |
| `tumblr.com` | `{blog}.tumblr.com` veya `www.tumblr.com/{blog}`. Resmi ekip blogu iki biçimde de profil işaretleriyle 200, kontroller 404. | Sherlock, alt alan adı biçimi | Otomatik |
| `twitch.tv` | `www.twitch.tv/{kanal}`. Marka kanalı 200 ve tam profil adresi içeren metaveri, kontrol 200 ve genel site metaverisi döndürdü. | Özel, manuel, Sherlock | Özel denetim |
| `twitter.com` | Eski `/{ad}` adresleri `x.com/{ad}` hizmetine yönleniyor. | Takma alan adı, X/Twitter özel ve manuel, Sherlock `Twitter` | `x.com` üzerinden otomatik |
| `vimeo.com` | `/{takma-ad}` ya da `/user{sayısal-id}`. Ekip profili 200 ve tam profil metaverisi, kontrol 404 verdi. `/about` da 200 döndüğü için genel sayfaları ayırmak gerekiyor. | Yerel, Sherlock | Otomatik |
| `vine.co` | Eski video ve profil yolları arşivsel bağlantılar olabilir. Çalışan kullanıcı adı araması doğrulanmadı. | Yok | Profil taraması yok |
| `vk.com` | `/{takma-ad}` kişisel veya topluluk sayfasına çözülebilir. Resmi ekip hesabı `/public{sayısal-id}` adresine yönlendi ve 200 verdi. Kontrol 404. Sherlock hata URL’si yanlışlıkla Quora’ya işaret ediyor. | Sherlock | Elle inceleme |
| `vsco.co` | `/{ad}`. Marka hesabına ait günlük sayfası web indeksinde görüldü. Bir istemcide iki istek 403 verdi. Uygulamanın istemcisinde `/{ad}/gallery` profili kullanıcı adıyla 200, uydurma adres 404 verdi. | Sherlock | Otomatik |
| `wattpad.com` | `www.wattpad.com/user/{ad}` ve önbellekte `/api/v3/users/{ad}/`. Canlı doğrudan istekler DNS ve bağlantı hatasına takıldı. Canlı ayrım doğrulanmadı. | Sherlock | Sherlock ile, canlı erişim doğrulanamadı |
| `wechat.com` | WeChat ID uygulama içi aramada kullanılıyor. Kullanıcı adıyla oturumsuz web profili doğrulanmadı. | Yok | Profil taraması yok |
| `whatsapp.com` | `wa.me/{ad}` kullanıcı adından sohbet başlatıyor. Denenen uydurma adlar da genel başlatıcıyı 200 ile döndürdü. Herkese açık profil doğrulanmadı. | Yok | Profil taraması yok |
| `whisper.sh` | Kök adres ve uydurma yol aynı 200 müzik şirketi sayfasını verdi. Eski sosyal hizmet için aktif profil rotası doğrulanmadı. | Yok | Profil taraması yok |
| `x.com` | `/{ad}`. Canlı marka profili tam profil metaverisiyle 200, kontrol profil bulunamadığını belirten 404 verdi. | Özel, manuel, Sherlock `Twitter` | Özel denetim |
| `xanga.com` | Geçmiş blog biçimi `{blog}.xanga.com`. Resmi ekip blogu web okuyucusunda içerik gösterdi. Doğrudan ana alan adı ve profil GET istekleri zaman aşımına uğradı. | Yok | Eski blog için elle inceleme |
| `xing.com` | `www.xing.com/profile/{Ad_Soyad[ek]}`. Canlı kurucu profili 200, kontrol 404. Kimlik, XING’in ad temelli profil kısa adresi. | Yok | Otomatik |
| `younow.com` | `www.younow.com/{ad}/`. Web iki tarafta da 200 döndü. Mevcut yayın bilgisi API’si, olumlu yanıtta `206` ve kullanıcı kimliği, kontrolde `102` ve kullanıcı bulunamadı mesajı verdi. | Sherlock | Otomatik |
| `youtube.com` | `www.youtube.com/@{handle}`. Marka kanalları kanal metaverisiyle 200, kontrol 404 verdi. Bazı adresler açılış sayfasına yönlenebiliyor. `/channel/{kanal-id}` ayrı ve kalıcı kimlik. | Yerel, özel, manuel, Sherlock | Özel denetim |
