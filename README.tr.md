# kvkk-app-legal

> [!WARNING]
> **Hukuki tavsiye değildir.** Bu araç taslak üretir; olduğu gibi güvenilecek hukuki belge değil. Ben yazılımcıyım, avukat değilim. Her cümleyi uygulamana göre kontrol etmek ve son metinleri bir avukata inceletmek senin sorumluluğunda. Hiçbir garanti verilmeden, olduğu gibi sunulur. Tam metin: [DISCLAIMER.md](DISCLAIMER.md).

**Uygulamanın gizlilik politikası, kullanım koşulları ve mağaza gizlilik cevapları için, kodunun gerçekte yaptığına dayanan taslaklar.**

App Store'a veya Google Play'e uygulama yükleyen bağımsız geliştiriciler için bir Claude Code eklentisi. Claude uygulamanı (ve sunucu kodunu) tarar, hangi servislere veri gittiğini ve hangi cihaz izinlerinin kullanıldığını bulur. Sadece koddan anlaşılamayanları sana sorar, sonra şunları yazar:

- KVKK ve GDPR'a göre yapılandırılmış **gizlilik politikası taslağı** (aydınlatma metni) ve **kullanım koşulları**, Türkçe ve İngilizce;
- GitHub Pages için **statik bir site**: App Store Connect'e ve Play Console'a yapıştıracağın Privacy Policy URL'si hazır olur;
- **App Store "App Privacy"** ve **Google Play "Data safety"** cevapların, inceleme notlarıyla birlikte;
- **15 maddelik yayın öncesi kontrol listesi**: uygulama içi hesap silme, kullanıcı içeriği için şikâyet/engelleme, yapay zekâ onayı, izin metinleri ve dahası.

[English README](README.md)

![Solda bir çalıştırmanın özeti, sağda eklentinin uydurma örnek uygulama için ürettiği gizlilik sayfası.](docs/demo.png)

<sub>Solda bir çalıştırmanın nasıl göründüğünün özeti. Sağda `build_site.py`'nin [`examples/tarif-defteri`](examples/tarif-defteri) içindeki uydurma örnek uygulama için ürettiği gerçek sayfa. Üretilen tüm dosyaları orada okuyabilirsin.</sub>

## Neden yaptım

Kendi uygulamam EvenUp'ı yayınlarken yasal kısım beklediğimden uzun sürdü. Apple uygulama içinden hesap silme ve grup sohbeti için şikâyet/engelleme istedi. Gizlilik etiketleri politikayla birebir uymalıydı. Politika, uygulamanın veri gönderdiği her servisi saymalıydı. Hazır metin üreticileri kodumu bilmediği için bunların yarısını atlıyordu.

Bu eklenti o sürecin genelleştirilmiş hâli. Esas kaynak kod: sunucun bir yapay zekâ API'sini çağırıyorsa, Resend ile e-posta atıyorsa ya da hataları Sentry'ye gönderiyorsa, politika bunu söyler ve mağaza cevapları da politikayla aynı şeyi söyler.

## Kurulum

Claude Code içinde:

```
/plugin marketplace add serayfirinciogullari/kvkk-app-legal
/plugin install kvkk-app-legal@kvkk-app-legal
```

Python 3 gerekir (yalnızca standart kütüphane).

## Kullanım

Projeni Claude Code'da aç ve şöyle bir şey yaz:

> gizlilik politikası lazım, App Store'a yükleyeceğim

> bu uygulama için KVKK aydınlatma metni ve kullanım koşulları yaz

> gizlilik politikamız hâlâ kodla uyuşuyor mu?

Claude sırayla:

1. ürünün hangi klasörlerden oluştuğunu sorar (uygulama + sunucu);
2. tarayıcıyı çalıştırır ve ilgili kodu okur;
3. veri envanterini gösterir, en fazla beş soru sorar (veri sorumlusu, hesap silme akışı, yaş sınırı, sunucu bölgesi, kodda görünmeyen veriler);
4. metinleri `legal/` altına yazar, `legal/site/`'ı oluşturur, mağaza cevaplarını ve kontrol listesini doldurur;
5. eksik kalanları, en önemlisinden başlayarak söyler.

Zaten bir politikan varsa tarayıcı onu kodla karşılaştırır: politikada unutulan servisleri ve politikada adı geçip kodda artık kullanılmayanları listeler.

## Tarayıcı neleri tanıyor

`package.json`, `requirements.txt`, `pyproject.toml`, `pubspec.yaml`, Gradle dosyaları, `Podfile`, Expo `app.json`, `Info.plist`, `AndroidManifest.xml`, barındırma ayar dosyaları ve `.env.example` içindeki değişken **adlarını** okur. Gerçek `.env` dosyalarını açmaz, gizli değerleri okumaz.

| Kategori | Örnekler |
|---|---|
| Yapay zekâ | OpenAI, Anthropic, Gemini, Groq, Mistral |
| Giriş ve veritabanı | Firebase, Supabase, Clerk, Auth0, Sign in with Apple, Google ile giriş, kendi Postgres/MongoDB'n |
| Barındırma ve depolama | Render, Vercel, Fly.io, Railway, Netlify, AWS S3, Cloudinary |
| Analiz ve hata kaydı | Firebase Analytics, PostHog, Mixpanel, Amplitude, Sentry, Crashlytics, Bugsnag |
| Reklam ve takip | AdMob, Meta SDK, AppsFlyer, App Tracking Transparency |
| Ödeme | Stripe, iyzico, RevenueCat, uygulama içi satın alma |
| Mesajlaşma | Expo push, FCM, OneSignal, Resend, SendGrid, Twilio, Netgsm |
| İzinler | kamera, galeri, rehber, konum, mikrofon, takvim, sağlık, Bluetooth, Face ID |

Eksik bir şey mi var? [`signatures.json`](plugins/kvkk-app-legal/skills/kvkk-app-legal/scripts/signatures.json) dosyasına ekleyebilirsin. Pull request'lere açığım.

## Hukuki tavsiye değildir

Bu araç kodunla uyuşmaya çalışan bir taslak yazar. Avukatın yerini tutmaz, hata yapabilir; kanunlar ve mağaza kuralları da değişir. Buradaki hiçbir şey KVKK'ya, GDPR'a veya mağaza kurallarına uygunluk garantisi değildir. Metinleri yayınlamadan önce bir avukata kontrol ettir; özellikle ticari bir ürünse, sağlık veya biyometrik veri işliyorsan, çocuklara hitap ediyorsan, ödeme alıyorsan ya da yurt dışına veri aktarıyorsan. Aracı kendi sorumluluğunda kullanırsın; bkz. [DISCLAIMER.md](DISCLAIMER.md) ve [MIT Lisansı](LICENSE).

## Lisans

MIT

---

**Seray Fırıncıoğulları** tarafından yapıldı. Yapay zekâ destekli ürünler geliştiren full-stack developer.
[LinkedIn](https://www.linkedin.com/in/seray-firinciogullari/) · serayfrncol@gmail.com · [Diğer projeler](https://github.com/serayfirinciogullari)
