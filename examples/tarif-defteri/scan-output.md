# Data inventory (from code)

Scanned: app, api

## Services that receive data
### ai
- **OpenAI (ABD)** [openai]: Text the user sends to AI features, and any images/files passed to the model. Transfer abroad: yes.
  - evidence: npm:openai (api/package.json); env:OPENAI_API_KEY (api/.env.example)
  - App Store label hint: User Content > Other User Content
  - Play Data safety hint: Messages > Other in-app messages, App activity > Other user-generated content
### backend
- **Supabase (bölge proje ayarına bağlı)** [supabase]: Auth accounts and everything stored in the database/storage. Transfer abroad: yes.
  - evidence: npm:@supabase/supabase-js (app/package.json, api/package.json); env:SUPABASE_URL (api/.env.example)
### auth
- **Google Sign-In (ABD)** [google-signin]: Name and email from the user's Google account. Transfer abroad: yes.
  - evidence: npm:@react-native-google-signin/google-signin (app/package.json)
  - App Store label hint: Contact Info > Name, Contact Info > Email Address
  - Play Data safety hint: Personal info > Name, Personal info > Email address
- **Sign in with Apple (ABD)** [apple-signin]: Name and email (or Apple relay email) from the user's Apple ID. Transfer abroad: yes.
  - evidence: npm:expo-apple-authentication (app/package.json)
  - App Store label hint: Contact Info > Name, Contact Info > Email Address
  - Play Data safety hint: Personal info > Email address
### hosting
- **Render (ABD / seçilen bölge)** [render]: Server and database hosting. Transfer abroad: yes.
  - evidence: file:render.yaml (api/render.yaml)
### diagnostics
- **Sentry (ABD veya AB)** [sentry]: Crash reports, device and OS information, possibly IP address. Transfer abroad: yes.
  - evidence: npm:@sentry/react-native (app/package.json); npm:@sentry/node (api/package.json); env:SENTRY_DSN (api/.env.example)
  - App Store label hint: Diagnostics > Crash Data, Diagnostics > Performance Data
  - Play Data safety hint: App info and performance > Crash logs, App info and performance > Diagnostics
### push
- **Expo Push Service + APNs + FCM (ABD)** [expo-push]: Push token for the device. Transfer abroad: yes.
  - evidence: npm:expo-notifications (app/package.json)
  - App Store label hint: Identifiers > Device ID (only if the token is linked to the user)
  - Play Data safety hint: Device or other IDs
### email
- **Resend (ABD)** [resend]: Recipient email address and email content (e.g. password reset). Transfer abroad: yes.
  - evidence: npm:resend (api/package.json); env:RESEND_API_KEY (api/.env.example)

## Device permissions
- **Kamera / Camera** [camera]
  - evidence: expo_plugin:expo-camera (app/app.json); expo_plugin:expo-image-picker (app/app.json); android_perm:android.permission.CAMERA (app/app.json)
- **Fotoğraf galerisi / Photo library** [photos]
  - evidence: expo_plugin:expo-image-picker (app/app.json)
- **Bildirimler / Notifications** [notifications]
  - evidence: expo_plugin:expo-notifications (app/app.json)

## Permission texts shown to users
- `expo-camera.cameraPermission`: Tarif Defteri, yemeğinin fotoğrafını çekebilmen için kameraya erişim istiyor.
- `expo-image-picker.photosPermission`: Tarif Defteri, galeriden yemek fotoğrafı seçebilmen için erişim istiyor.

Note: a scan finds what the code can do, not how it is used. Confirm each item with the developer.
