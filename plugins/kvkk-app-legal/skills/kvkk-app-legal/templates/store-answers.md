<!--
TEMPLATE: what to click in App Store Connect and Google Play Console, plus a pre-release checklist.
Fill it from the confirmed inventory. Write it in the user's language; keep store field names in English
exactly as the consoles show them. Delete the store the app doesn't ship to. Remove these comments.
-->
# {{APP_NAME}}: store answers and release checklist

_Prepared on {{DATE}} from the confirmed data inventory. Re-check after adding any SDK or permission._

## 1. URLs to paste

| Field | Value |
|---|---|
| App Store Connect → App Information → **Privacy Policy URL** | {{PRIVACY_URL}} |
| App Store Connect → **User Privacy Choices URL** (optional) | {{PRIVACY_URL}}#… or leave empty |
| App Store Connect → **EULA** | Apple's standard EULA, or {{TERMS_URL}} if you want your own |
| Google Play Console → App content → **Privacy policy** | {{PRIVACY_URL}} |
| Google Play Console → App content → Data safety → **Delete account URL** | {{DELETE_ACCOUNT_URL}} <!-- a web page explaining in-app deletion and offering a request route (e-mail is fine) --> |

## 2. App Store: App Privacy

**"Do you or your third-party partners collect data from this app?"** → {{YES_NO}}

<!-- One row per data type. "Collected" means it leaves the device and is kept longer than needed to serve the request.
     Linked to the user: Yes if it's tied to an account. Tracking: Yes ONLY if combined with other companies' data for ads,
     or shared with data brokers. Purposes: App Functionality, Analytics, Product Personalization, Developer's Advertising,
     Third-Party Advertising, Other. -->
| Category | Data type | Linked to user | Used for tracking | Purpose | Why (from inventory) |
|---|---|---|---|---|---|
| {{CATEGORY}} | {{TYPE}} | {{Y/N}} | {{Y/N}} | {{PURPOSE}} | {{WHY}} |

**Leave unchecked:** {{TYPES_NOT_COLLECTED}}

## 3. Google Play: Data safety

- Does your app collect or share any of the required user data types? → {{YES_NO}}
- Is all of the user data collected by your app encrypted in transit? → {{YES_IF_HTTPS_EVERYWHERE}}
- Do you provide a way for users to request that their data is deleted? → {{YES_NO}}

<!-- "Shared" in Play's sense = sent to a third party EXCEPT service providers acting on your behalf, legal requests,
     or user-initiated transfers. So OpenAI/Render/Firebase as processors usually means Collected: Yes, Shared: No. -->
| Data type | Collected | Shared | Optional? | Purpose |
|---|---|---|---|---|
| {{PLAY_TYPE}} | {{Y/N}} | {{Y/N}} | {{REQUIRED/OPTIONAL}} | {{App functionality / Analytics / ...}} |

## 4. Review notes (English, for the reviewer)

```
{{APP_NAME}} is {{ONE_LINE}}.

Demo account: {{DEMO_USER}} / (password entered in the Sign-in information fields)

ACCOUNT DELETION (Guideline 5.1.1(v)): {{IN_APP_DELETION_PATH}}.
USER-GENERATED CONTENT (Guideline 1.2): {{REPORT_BLOCK_HOW}}. Reports are reviewed within {{REVIEW_TIME}}.
AI FEATURE: on first use a consent dialog explains that {{DATA}} is sent to {{AI_PROVIDER}}.
PERMISSIONS: {{PERMISSION}}: {{WHEN_AND_WHY}}.
SIGN IN WITH APPLE is offered next to {{OTHER_LOGIN_METHODS}}.
```

## 5. Pre-release checklist

Mark each one ✅ / ❌ / n/a from the code, and say where you checked.

| # | Check | Why it matters | Status |
|---|---|---|---|
| 1 | Account can be deleted **inside the app**, not only by e-mail | Apple 5.1.1(v), Google Play account deletion policy | |
| 2 | A web page explains account deletion (Play asks for a URL) | Google Play Data safety | |
| 3 | Privacy policy and terms are reachable **inside the app** (settings / sign-up screen) | Apple 5.1.1(i), Play policy | |
| 4 | If third-party login (Google, Facebook…) exists, an equivalent privacy-focused login is offered too (Sign in with Apple qualifies) | Apple 4.8 | |
| 5 | User-to-user content has **report**, **block**, and a terms clause with no tolerance for abuse | Apple 1.2 | |
| 6 | AI features that send personal data ask for **consent before first use** and name the provider | Apple 5.1.2(i), KVKK transparency | |
| 7 | Every permission prompt text says **why**, in the app's language | Apple 5.1.1(ii), rejection if vague | |
| 8 | No permission is requested that the app doesn't use (e.g. WRITE_CONTACTS when only reading) | Play permissions policy, data minimisation | |
| 9 | Ad/attribution SDKs: ATT prompt shown before tracking; labels say "Used for tracking" | Apple 5.1.2, ATT | |
| 10 | Privacy policy names **every** service in the inventory (scan_app.py --policy shows gaps) | KVKK md. 10, store label consistency | |
| 11 | Store labels match the policy (same data types, same providers) | Mismatches are a common rejection reason | |
| 12 | Age limit in the terms matches the store age rating | Consistency | |
| 13 | Contact e-mail in the policy works and is monitored | KVKK md. 13 requests must be answered within 30 days | |
| 14 | VERBİS: check whether registration is required (most small apps run by individuals are exempt, but verify against the current Board decisions) | KVKK md. 16 | |
| 15 | Explicit consent texts are **separate** from the policy and not bundled with "I accept the terms" | KVKK: consent must be specific and freely given | |
