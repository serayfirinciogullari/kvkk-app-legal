# kvkk-app-legal

> [!WARNING]
> **Not legal advice.** This tool produces drafts, not legal documents you can rely on as they are. I'm a developer, not a lawyer. You are responsible for checking every statement against your app and for having the final texts reviewed by a qualified lawyer. Provided as is, without warranty. Full text: [DISCLAIMER.md](DISCLAIMER.md).

**Draft privacy policy, terms of use and store privacy answers for your app, based on what your code actually does.**

A Claude Code plugin for indie developers shipping to the App Store or Google Play, especially from Turkey. Claude scans your app (and its backend) for the services and device permissions it uses, asks you only what the code can't tell it, then writes:

- a **draft privacy policy** structured around KVKK and GDPR (aydınlatma metni) and **terms of use**, in Turkish and English;
- a **static site** for GitHub Pages, so you have a Privacy Policy URL to paste into App Store Connect and Play Console;
- your **App Store "App Privacy"** and **Google Play "Data safety"** answers, plus review notes;
- a **15-point release checklist**: in-app account deletion, report/block for user content, AI consent, permission texts, and more.

[Türkçe README](README.tr.md)

![Left: a summary of a run. Right: the privacy policy page the plugin generated for a fictional example app.](docs/demo.png)

<sub>Left: a summary of what a run looks like. Right: the real page `build_site.py` generated for the fictional example app in [`examples/tarif-defteri`](examples/tarif-defteri), where you can read every generated file.</sub>

## Why I built this

When I shipped my app EvenUp, the legal part took longer than I expected. Apple wanted in-app account deletion and report/block for the group chat. The privacy labels had to match the policy. The policy had to name every service the app sends data to. Generic generators knew nothing about my code, so they missed half of it.

This plugin is that process, generalised. The code is the source of truth: if your backend calls an AI API, sends e-mail through Resend or reports crashes to Sentry, the policy says so, and the store answers match it.

## Install

In Claude Code:

```
/plugin marketplace add serayfirinciogullari/kvkk-app-legal
/plugin install kvkk-app-legal@kvkk-app-legal
```

Needs Python 3 (standard library only).

## Use

Open your project in Claude Code and say, in Turkish or English:

> gizlilik politikası lazım, App Store'a yükleyeceğim

> write a privacy policy and the App Store privacy labels for this app

> does our privacy policy still match the code?

Claude will:

1. ask which folders make up the product (app + backend);
2. run the scanner and read the relevant code;
3. show you the data inventory and ask up to five questions (data controller, deletion flow, age limit, server region, anything the code can't see);
4. write the documents under `legal/`, build `legal/site/`, and fill in the store answers and checklist;
5. tell you what's still missing, most serious first.

Already have a policy? The scanner compares it with the code and lists services the policy forgets, and providers it names that the code no longer uses.

## What the scanner recognises

Reads `package.json`, `requirements.txt`, `pyproject.toml`, `pubspec.yaml`, Gradle files, `Podfile`, Expo `app.json`, `Info.plist`, `AndroidManifest.xml`, hosting configs and the variable **names** in `.env.example`. It never opens real `.env` files or reads secret values.

| Category | Examples |
|---|---|
| AI | OpenAI, Anthropic, Gemini, Groq, Mistral |
| Auth and backend | Firebase, Supabase, Clerk, Auth0, Sign in with Apple, Google Sign-In, your own Postgres/MongoDB |
| Hosting and storage | Render, Vercel, Fly.io, Railway, Netlify, AWS S3, Cloudinary |
| Analytics and crashes | Firebase Analytics, PostHog, Mixpanel, Amplitude, Sentry, Crashlytics, Bugsnag |
| Ads and tracking | AdMob, Meta SDK, AppsFlyer, App Tracking Transparency |
| Payments | Stripe, iyzico, RevenueCat, in-app purchases |
| Messaging | Expo push, FCM, OneSignal, Resend, SendGrid, Twilio, Netgsm |
| Permissions | camera, photos, contacts, location, microphone, calendar, health, Bluetooth, Face ID |

Missing something? Add it to [`signatures.json`](plugins/kvkk-app-legal/skills/kvkk-app-legal/scripts/signatures.json). Pull requests welcome.

## Not legal advice

This tool writes a draft that tries to match your code. It does not replace a lawyer, it can be wrong, and laws and store policies change. Nothing here guarantees compliance with KVKK, the GDPR or any store policy. Have a lawyer review the texts before you publish them, especially for a commercial product or if you process health or biometric data, target children, take payments, or transfer data abroad. You use the tool at your own risk; see [DISCLAIMER.md](DISCLAIMER.md) and the [MIT License](LICENSE).

## License

MIT

---

Built by **Seray Fırıncıoğulları**, full-stack developer building AI-powered products.
[LinkedIn](https://www.linkedin.com/in/seray-firinciogullari/) · serayfrncol@gmail.com · [More projects](https://github.com/serayfirinciogullari)
