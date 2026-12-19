# Answers from the (fictional) developer

What the developer told Claude in step 3, after seeing the inventory. Everything below is invented for this example.

- Data controller: Örnek Geliştirici, kvkk@tarifdefteri.example
- AI: the "Ne pişirsem?" screen sends the user's text and, if attached, one dish photo to OpenAI to suggest recipes. A consent dialog appears on first use.
- Users can publish recipes and comment on other people's recipes. Long-press a comment to report it or block its author. Reports are reviewed within 24 hours.
- Weekly recipe e-mail (via Resend) is opt-in from settings.
- Supabase project and Render service both run in Frankfurt.
- Sentry: sendDefaultPii is off; no IP addresses stored.
- Account deletion: Profil → Ayarlar → Hesabı sil. Account closes at once; everything is deleted within 30 days, backups roll over within 30 more days.
- Age limit: 13+.
