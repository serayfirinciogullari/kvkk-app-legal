# Tarif Defteri Gizlilik Politikası ve Aydınlatma Metni

_Son güncelleme: 19 Aralık 2026_

Bu metin, Tarif Defteri uygulamasının ("Uygulama") hangi kişisel verilerini topladığını, neden ve hangi hukuki sebeple işlediğini, kimlerle paylaştığını ve haklarını açıklar. 6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) md. 10 kapsamındaki aydınlatma metni olarak da geçerlidir.

**Veri sorumlusu:** Örnek Geliştirici · **kvkk@tarifdefteri.example**

## 1. Topladığımız veriler ve neden

| Veri | Ne zaman | Neden (amaç) | Hukuki sebep |
|---|---|---|---|
| Ad, e-posta | Apple veya Google ile giriş yaptığında | Hesabını oluşturmak ve giriş yapabilmen için | Sözleşmenin kurulması ve ifası (md. 5/2-c) |
| Paylaştığın tarifler, fotoğraflar ve yorumlar | Tarif veya yorum paylaştığında | Diğer kullanıcıların görebilmesi için | Sözleşmenin ifası (md. 5/2-c) |
| "Ne pişirsem?" ekranına yazdıkların ve eklediğin fotoğraf | Bu özelliği kullandığında | Sana tarif önermek için (bkz. madde 3) | Açık rıza (md. 5/1) |
| Bildirim (push) anahtarı | Bildirimlere izin verdiğinde | Yorum ve beğeni bildirimi göndermek için | Sözleşmenin ifası (md. 5/2-c) |
| E-posta adresi (haftalık bülten için) | Ayarlardan bülteni açtığında | Haftalık tarif e-postası göndermek için | Açık rıza (md. 5/1) |
| Hata kayıtları (cihaz modeli, işletim sistemi sürümü, hata anı) | Uygulama çöktüğünde | Hataları bulup düzeltmek için | Meşru menfaat (md. 5/2-f) |

Reklam amaçlı takip yapmıyoruz. Verilerini satmıyoruz.

**Cihaz izinleri:**
- Kamera ve fotoğraf galerisi: yalnızca yemek fotoğrafı çekerken veya seçerken istenir. Seçtiğin fotoğraf, tarifini paylaştığında veya "Ne pişirsem?" ekranına eklediğinde sunucuya gönderilir.
- Bildirimler: izin vermezsen Uygulama bildirimsiz çalışır.

## 2. Verileri paylaştığımız hizmet sağlayıcılar

Verilerini yalnızca Uygulamanın çalışması için gereken hizmet sağlayıcılarla, gerektiği kadar paylaşırız:

| Hizmet sağlayıcı | Ne için | Konum |
|---|---|---|
| Supabase | Hesaplar, veritabanı ve fotoğraf depolama | Almanya (Frankfurt) |
| Render | Sunucu barındırma | Almanya (Frankfurt) |
| OpenAI | Tarif önerisi (yalnızca "Ne pişirsem?" kullanıldığında) | ABD |
| Apple ve Google | O yöntemle giriş yaptığında kimlik doğrulama | ABD |
| Expo, Apple Push Notification Service, Firebase Cloud Messaging | Bildirim iletimi | ABD |
| Resend | Haftalık bülten e-postası (yalnızca açtıysan) | ABD |
| Sentry | Hata kayıtları | ABD |

Paylaştığın tarifleri ve yorumları Uygulamanın diğer kullanıcıları görebilir.

## 3. Yapay zekâ özellikleri

"Ne pişirsem?" özelliğini kullandığında şu veriler **OpenAI** (ABD) sunucularına gönderilir:

- bu ekrana yazdığın metin (ör. elindeki malzemeler),
- eklediysen bir yemek fotoğrafı.

Bu veriler yalnızca sana tarif önermek için işlenir. Özelliği ilk kullanışında senden ayrıca onay istenir; onay vermezsen Uygulamanın geri kalanını kullanmaya devam edebilirsin.

## 4. Yurt dışına aktarım

Hizmet sağlayıcılarımızın sunucuları Türkiye dışındadır (Almanya ve ABD). Bu nedenle kişisel verilerin yurt dışına aktarılır. Aktarım, KVKK md. 9'da sayılan şartlara uygun olarak yapılır.

## 5. Saklama süresi ve hesap silme

Verilerini hesabın açık olduğu sürece saklarız. Hesabını **Profil → Ayarlar → Hesabı sil** adımlarıyla uygulama içinden silebilirsin. Hesabın hemen kapatılır; tariflerin, yorumların, fotoğrafların ve hesap bilgilerin 30 gün içinde silinir. Yedeklerdeki kopyalar en geç 30 gün sonra yedek döngüsüyle birlikte silinir.

## 6. Hakların (KVKK md. 11)

KVKK md. 11 uyarınca şu haklara sahipsin:

- kişisel verilerinin işlenip işlenmediğini öğrenme ve işlenmişse bilgi talep etme,
- işlenme amacını ve amacına uygun kullanılıp kullanılmadığını öğrenme,
- yurt içinde veya yurt dışında aktarıldığı üçüncü kişileri bilme,
- eksik veya yanlış işlenmişse düzeltilmesini isteme,
- KVKK md. 7 şartları çerçevesinde silinmesini veya yok edilmesini isteme,
- düzeltme ve silme işlemlerinin, verilerin aktarıldığı üçüncü kişilere bildirilmesini isteme,
- münhasıran otomatik sistemlerle analiz edilmesi sonucu aleyhine bir sonuç çıkmasına itiraz etme,
- kanuna aykırı işleme nedeniyle zarara uğrarsan zararın giderilmesini talep etme.

Bu hakları kullanmak için **kvkk@tarifdefteri.example** adresine yazabilirsin. Talebini en geç 30 gün içinde ücretsiz olarak sonuçlandırırız.

Avrupa Birliği'nde yaşıyorsan GDPR kapsamındaki erişim, düzeltme, silme, işlemeyi kısıtlama, itiraz ve veri taşınabilirliği haklarını da aynı adresten kullanabilir, bulunduğun ülkenin veri koruma otoritesine şikâyette bulunabilirsin.

## 7. Güvenlik

Uygulama ile sunucu arasındaki tüm trafik HTTPS ile şifrelenir. Oturum anahtarları cihazında güvenli depolamada tutulur. Hata kayıtlarında IP adresi saklanmaz.

## 8. Çocuklar

Tarif Defteri, 13 yaşından küçüklere yönelik değildir ve onlardan bilerek veri toplamaz.

## 9. Değişiklikler

Bu metni güncellersek tarihini değiştiririz. Önemli değişiklikleri Uygulama içinde duyururuz.

## 10. İletişim

**Örnek Geliştirici** · **kvkk@tarifdefteri.example**
