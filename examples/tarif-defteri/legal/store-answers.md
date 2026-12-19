# Tarif Defteri: store answers and release checklist

_Prepared on 19 December 2026 from the confirmed data inventory. Re-check after adding any SDK or permission._

## 1. URLs to paste

| Field | Value |
|---|---|
| App Store Connect → App Information → **Privacy Policy URL** | https://example.github.io/tarif-defteri-legal/tr/gizlilik/ |
| App Store Connect → **EULA** | Apple's standard EULA |
| Google Play Console → App content → **Privacy policy** | https://example.github.io/tarif-defteri-legal/tr/gizlilik/ |
| Google Play Console → Data safety → **Delete account URL** | https://example.github.io/tarif-defteri-legal/tr/gizlilik/ (section 5 explains in-app deletion and the e-mail route) |

## 2. App Store: App Privacy

**"Do you or your third-party partners collect data from this app?"** → Yes

| Category | Data type | Linked to user | Used for tracking | Purpose | Why (from inventory) |
|---|---|---|---|---|---|
| Contact Info | Name | Yes | No | App Functionality | Apple / Google sign-in |
| Contact Info | Email Address | Yes | No | App Functionality, Developer's Advertising or Marketing | Sign-in; opt-in weekly newsletter |
| User Content | Photos or Videos | Yes | No | App Functionality | Dish photos in recipes and in "Ne pişirsem?" |
| User Content | Other User Content | Yes | No | App Functionality | Recipes, comments, text sent to the AI feature |
| Identifiers | User ID | Yes | No | App Functionality | Supabase account ID |
| Identifiers | Device ID | Yes | No | App Functionality | Push token linked to the account |
| Diagnostics | Crash Data | No | No | App Functionality | Sentry, no IP stored |

**Leave unchecked:** Health & Fitness, Financial Info, Location, Sensitive Info, Contacts, Browsing History, Search History, Purchases, Usage Data, Other Data.

## 3. Google Play: Data safety

- Does your app collect or share any of the required user data types? → Yes
- Is all of the user data collected by your app encrypted in transit? → Yes
- Do you provide a way for users to request that their data is deleted? → Yes

| Data type | Collected | Shared | Optional? | Purpose |
|---|---|---|---|---|
| Personal info → Name | Yes | No | Required | App functionality, Account management |
| Personal info → Email address | Yes | No | Required | App functionality, Account management, Developer communications |
| Personal info → User IDs | Yes | No | Required | App functionality, Account management |
| Photos and videos → Photos | Yes | No | Optional | App functionality |
| App activity → Other user-generated content | Yes | No | Optional | App functionality |
| App info and performance → Crash logs | Yes | No | Required | Analytics |
| Device or other IDs | Yes | No | Optional | App functionality |

Service providers (Supabase, Render, OpenAI, Sentry, Resend, Expo) process data on your behalf, so Play counts it as collected, not shared.

## 4. Review notes (English, for the reviewer)

```
Tarif Defteri is a recipe notebook: users save and share recipes and comment on each other's recipes.

Demo account: reviewer@tarifdefteri.example / (password entered in the Sign-in information fields)

ACCOUNT DELETION (Guideline 5.1.1(v)): Profil → Ayarlar → Hesabı sil.
USER-GENERATED CONTENT (Guideline 1.2): long-press any comment to report it or block its author. Reports are reviewed within 24 hours.
AI FEATURE: on first use of "Ne pişirsem?", a consent dialog explains that the typed text and an optional photo are sent to OpenAI.
PERMISSIONS: Camera / Photos: only when taking or picking a dish photo. Notifications: comment and like alerts.
SIGN IN WITH APPLE is offered next to Google sign-in.
```

## 5. Pre-release checklist

This example has no app code, so statuses come from the developer's answers. In a real run each row says where in the code it was checked.

| # | Check | Status |
|---|---|---|
| 1 | Account deletion inside the app | ✅ Profil → Ayarlar → Hesabı sil |
| 2 | Web page explaining account deletion | ✅ privacy policy section 5 |
| 3 | Policy and terms reachable inside the app | ❌ add links to Ayarlar and the sign-in screen |
| 4 | Equivalent privacy-focused login next to Google | ✅ Sign in with Apple |
| 5 | Report, block and no-tolerance clause | ✅ |
| 6 | AI consent before first use, provider named | ✅ |
| 7 | Permission texts say why | ✅ camera and photos texts are specific |
| 8 | No unused permissions | ✅ |
| 9 | ATT / tracking | n/a, no ad SDKs |
| 10 | Policy names every service in the inventory | ✅ |
| 11 | Store labels match the policy | ✅ |
| 12 | Age limit matches store rating | ✅ 13+ |
| 13 | Contact e-mail monitored | ❓ developer to confirm |
| 14 | VERBİS registration checked | ❓ developer to check against current Board decisions |
| 15 | Explicit consent asked separately (AI, newsletter) | ✅ separate dialog and settings toggle |
