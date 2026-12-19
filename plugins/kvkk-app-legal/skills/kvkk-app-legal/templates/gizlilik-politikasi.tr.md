<!--
ŞABLON: KVKK md. 10 aydınlatma yükümlülüğünü karşılayan gizlilik politikası.
Claude için kurallar:
- {{...}} alanlarını tarama sonucu ve geliştiricinin cevaplarıyla doldur. Bilinmeyen hiçbir şeyi uydurma; sor.
- Uygulamada olmayan satırları ve bölümleri sil (ör. yapay zekâ yoksa 3. bölüm gider).
- Sade, "sen" diliyle yaz. Kısa cümleler. Hukuki terimi ilk geçtiği yerde parantez içinde açıkla.
- Bu yorum bloklarını son metinden çıkar.
-->
# {{UYGULAMA_ADI}} Gizlilik Politikası ve Aydınlatma Metni

_Son güncelleme: {{TARİH}}_

Bu metin, {{UYGULAMA_ADI}} uygulamasının ("Uygulama") hangi kişisel verilerini topladığını, neden ve hangi hukuki sebeple işlediğini, kimlerle paylaştığını ve haklarını açıklar. 6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) md. 10 kapsamındaki aydınlatma metni olarak da geçerlidir.

**Veri sorumlusu:** {{VERİ_SORUMLUSU_ADI}} <!-- gerçek kişi ya da şirket unvanı --> · {{ADRES_VARSA}} · **{{İLETİŞİM_EPOSTA}}**

## 1. Topladığımız veriler ve neden

| Veri | Ne zaman | Neden (amaç) | Hukuki sebep |
|---|---|---|---|
<!-- Her veri türü için bir satır. Hukuki sebep seçenekleri (KVKK md. 5):
     - "Sözleşmenin kurulması/ifası (md. 5/2-c)": hesabı açmak, uygulamanın temel işlevi
     - "Hukuki yükümlülük (md. 5/2-ç)": ör. fatura, kayıt saklama zorunluluğu
     - "Meşru menfaat (md. 5/2-f)": güvenlik, hata ayıklama, kötüye kullanımı önleme
     - "Açık rıza (md. 5/1)": zorunlu olmayan her şey (pazarlama, reklam takibi, isteğe bağlı yapay zekâ özelliği vb.)
     Özel nitelikli veri (sağlık, biyometrik vb., md. 6) varsa ayrıca belirt ve açık rıza al. -->
| {{VERİ}} | {{NE_ZAMAN}} | {{AMAÇ}} | {{HUKUKİ_SEBEP}} |

<!-- Doğruysa bırak, değilse sil: -->
Reklam amaçlı takip yapmıyoruz. Verilerini satmıyoruz.

**Cihaz izinleri:** <!-- her izin için ne zaman istendiği ve verinin cihazdan çıkıp çıkmadığı. Ör: -->
- {{İZİN}}: {{NE_İÇİN_VE_VERİ_CİHAZDAN_ÇIKIYOR_MU}}

## 2. Verileri paylaştığımız hizmet sağlayıcılar

Verilerini yalnızca Uygulamanın çalışması için gereken hizmet sağlayıcılarla, gerektiği kadar paylaşırız:

| Hizmet sağlayıcı | Ne için | Konum |
|---|---|---|
| {{SAĞLAYICI}} | {{NE_İÇİN}} | {{ÜLKE}} |

## 3. Yapay zekâ özellikleri
<!-- Sadece uygulama kullanıcı verisini bir yapay zekâ sağlayıcısına gönderiyorsa. Sağlayıcıyı KODDAN doğrula. -->
{{ÖZELLİK_ADI}} özelliğini kullandığında şu veriler **{{AI_SAĞLAYICI}}** ({{ÜLKE}}) sunucularına gönderilir:

- {{GÖNDERİLEN_VERİ}}

Bu veriler yalnızca {{AMAÇ}} için işlenir. <!-- Sağlayıcının API verilerini model eğitiminde kullanıp kullanmadığını, onun GÜNCEL koşullarından kontrol edip yaz; emin değilsen bu cümleyi yazma. --> Özelliği ilk kullanışında senden ayrıca onay istenir; onay vermezsen Uygulamanın geri kalanını kullanmaya devam edebilirsin.

## 4. Yurt dışına aktarım

Bazı hizmet sağlayıcılarımızın sunucuları Türkiye dışındadır ({{ÜLKELER}}). Bu nedenle kişisel verilerin yurt dışına aktarılır. Aktarım, KVKK md. 9'da sayılan şartlara uygun olarak yapılır. <!-- Hangi mekanizmanın kullanıldığını geliştiriciyle netleştir (ör. standart sözleşme, açık rıza) ve buraya yaz. Bu, bir hukukçuya danışılması gereken noktadır. -->

## 5. Saklama süresi ve hesap silme

Verilerini hesabın açık olduğu sürece saklarız. Hesabını **{{UYGULAMA_İÇİ_SİLME_YOLU}}** adımlarıyla uygulama içinden silebilirsin. {{SİLME_SONRASI_NE_OLUYOR}} <!-- ör. geri dönüş süresi, hangi verinin silindiği, anonimleştirilerek kalan kayıtlar, yasal saklama zorunlulukları -->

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

Bu hakları kullanmak için **{{İLETİŞİM_EPOSTA}}** adresine yazabilirsin. Talebini en geç 30 gün içinde ücretsiz olarak sonuçlandırırız.

<!-- AB'de kullanıcı varsa ekle: -->
Avrupa Birliği'nde yaşıyorsan GDPR kapsamındaki erişim, düzeltme, silme, işlemeyi kısıtlama, itiraz ve veri taşınabilirliği haklarını da aynı adresten kullanabilir, bulunduğun ülkenin veri koruma otoritesine şikâyette bulunabilirsin.

## 7. Güvenlik

{{GÜVENLİK_ÖNLEMLERİ}} <!-- sadece gerçekten uygulananlar: HTTPS, şifre hash'leme, güvenli depolama (Keychain/Keystore), erişim kısıtları... -->

## 8. Çocuklar

{{UYGULAMA_ADI}}, {{YAŞ_SINIRI}} yaşından küçüklere yönelik değildir ve onlardan bilerek veri toplamaz.

## 9. Değişiklikler

Bu metni güncellersek tarihini değiştiririz. Önemli değişiklikleri Uygulama içinde duyururuz.

## 10. İletişim

**{{VERİ_SORUMLUSU_ADI}}** · **{{İLETİŞİM_EPOSTA}}**
