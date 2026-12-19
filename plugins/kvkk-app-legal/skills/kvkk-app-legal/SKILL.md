---
name: kvkk-app-legal
description: Generate a KVKK/GDPR privacy policy (aydınlatma metni), terms of use, App Store "App Privacy" and Google Play "Data safety" answers, and a pre-release checklist for a mobile or web app, by scanning its code for the data it actually collects and the services it sends data to. Publishes the texts as a static site for GitHub Pages. Use when the user says "gizlilik politikası yaz", "KVKK metni", "aydınlatma metni", "kullanım koşulları", "privacy policy for my app", "App Store privacy labels", "Data safety form", "uygulamamı App Store'a / Play Store'a yükleyeceğim", or asks whether their existing policy matches their code — even if they don't name the skill.
---

# kvkk-app-legal

Write legal texts that match what the app's code really does. A policy that forgets a service is the usual cause of store rejections and of KVKK complaints, so the code is the source of truth and the developer confirms every line.

Answer in the user's language. Produce the documents in Turkish and English unless the user asks for only one.

## Ground rules

- **Never invent facts.** Data controller name, e-mail, retention periods, deletion flow, age limit, hosting region: if the code or the user didn't give it, ask. Leave nothing as a guess in the final text.
- **This is not legal advice.** Before step 1, tell the user in one or two sentences that you will produce drafts, not legal advice, and that a lawyer should review them before publishing. Repeat it at the start of the final summary, adding that it matters most for commercial products, special-category data (health, biometrics), children, payments, or cross-border transfers.
- **Never promise compliance.** Don't call the texts "KVKK uyumlu", "compliant", "approved" or "guaranteed to pass review". Say what they cover and what still needs checking.
- **Never read secrets.** Do not open `.env`, key files or credential JSON contents. The scanner reads only manifests, configs and the variable *names* in `.env.example`-style files.
- Write plainly: "sen" in Turkish, "you" in English, short sentences, a legal term explained the first time it appears.

## Step 1: Find the code

Ask which folders make up the product if it isn't obvious. A mobile app often has a separate backend repo, and the backend is where AI, e-mail and database providers live. Scan them together.

## Step 2: Scan

```bash
python3 "<skill-dir>/scripts/scan_app.py" --root <app-folder> [--root <backend-folder>] [--policy <existing-policy.md>]
```

(`python` on Windows.) Add `--json` if you want to process the result. With `--policy`, the scan also lists services used in code but missing from the existing policy, and providers named in the policy that the code no longer uses.

Then **read the code yourself** for what a manifest can't show:
- what is actually sent to each AI provider (grep the client file: prompts, images, member names…);
- which screens use the camera, contacts, location, and whether that data leaves the device;
- whether contacts are uploaded in bulk or one picked contact is used;
- the account deletion route and what happens to the data (hard delete, anonymise, grace period);
- report/block for user-generated content, and any AI consent dialog;
- logging: what goes into server logs and crash reports.

## Step 3: Confirm the inventory with the user

Show a short table: **data → when → why → who receives it → leaves Turkey?** Mark each row *found in code* or *assumed*. List the warnings from the scan. Ask only the questions you couldn't answer from the code, in one message:

1. Data controller (name or company) and the contact e-mail for KVKK requests.
2. Account deletion: where in the app, and what happens afterwards (grace period, what is kept and why).
3. Age limit (13+ is common; it must match the store age rating).
4. Where the database and servers run (region), if config didn't show it.
5. Anything the app collects that the scan can't see (e.g. a web form, a newsletter, support chat).

Wait for the answers. Do not write documents on assumptions.

## Step 4: Write the documents

Use the templates in `<skill-dir>/templates/`:

| Output | Template |
|---|---|
| `legal/tr/gizlilik-politikasi.md` | `gizlilik-politikasi.tr.md` |
| `legal/tr/kullanim-kosullari.md` | `kullanim-kosullari.tr.md` |
| `legal/en/privacy-policy.md` | `privacy-policy.en.md` |
| `legal/en/terms-of-use.md` | `terms-of-use.en.md` |
| `legal/store-answers.md` | `store-answers.md` |

Rules while filling them:
- Every service in the confirmed inventory appears in the provider table. Every data row has a legal basis (KVKK md. 5). Anything optional (marketing, ad tracking, an optional AI feature) is based on explicit consent, and that consent is asked separately in the app, not bundled into "I accept the terms".
- Delete sections that don't apply (no AI → no AI section; no user content → no conduct section; no payments → no fees section). Remove all template comments and `{{…}}` placeholders.
- TR and EN must say the same thing: same rows, same providers, same periods.
- Prefer the user's existing folder if the project already has one (e.g. `docs/legal/`); ask before overwriting existing legal files and show a diff instead.

## Step 5: Build the site

Write `legal/legal.json` (format at the top of `scripts/build_site.py`), then:

```bash
python3 "<skill-dir>/scripts/build_site.py" legal
```

It writes `legal/site/` with `tr/gizlilik/`, `tr/kosullar/`, `en/privacy/`, `en/terms/` and an index page; it refuses to build while any `{{…}}` remains. Explain how to publish it: GitHub Pages (Settings → Pages → deploy from a branch, folder `/docs` or a `gh-pages` branch) or any static host. The repo that serves the pages must be **public** on a free GitHub plan; the app code can stay private if the legal site lives in its own small repo. Do not push or change repo visibility yourself unless the user asks.

## Step 6: Store answers and checklist

Fill `legal/store-answers.md`: the URLs, App Store App Privacy rows, Play Data safety rows, reviewer notes, and the 15-point checklist with ✅ / ❌ / n/a and where you checked each one. Remind the user to put the policy and terms links inside the app (settings and sign-up screen).

## Step 7: Hand over

Reply in the user's language with:
1. The not-legal-advice line: these are drafts, not legal advice; check every statement against the app and have a lawyer review them before publishing.
2. The files you created.
3. Open ❌ items from the checklist, most serious first, each with the file to change.
4. What to paste where (privacy URL, deletion URL).
5. "Re-run this skill after adding any SDK, permission or AI feature."
