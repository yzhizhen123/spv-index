# Privacy Policy

**App:** SPV – Private Photo Vault (iOS)
**Developer:** an independent individual developer ("we", "us", "our")
**Contact:** a26225737@gmail.com
**Last updated:** December 25, 2026
**Effective date:** December 25, 2026

---

## 1. The short version

- **There is no account and no sign-up.** We do not run a server for your content.
- **Your photos, videos, audio recordings and files stay on your device.** We never receive them and cannot access them.
- **We do not sell your personal information.**
- The app uses **Google Firebase Analytics** (usage statistics) and **Google AdMob** (advertising in the free version). These services may collect device and usage data as described in Section 5.
- **Purchases are processed by Apple.** We never see your card details.
- **Backups happen only when you start them** — or when the optional automatic backup you enable runs (at most once a day after changes) — to a storage destination you control (Section 7).

---

## 2. Who we are

SPV is developed and published by an individual developer, not a company. Because of that, there is no corporate server, no user database, and no backend that stores vault content.

For any privacy question, request, or complaint, contact us at **a26225737@gmail.com**. We aim to reply within 7 days.

This policy applies to the SPV iOS app and to the App Store product page. It does not apply to any third-party service you choose to connect (Section 7), each of which has its own policy.

---

## 3. Information that stays on your device

The following is created and stored **only inside the app's private storage on your device**:

- Photos, videos, audio files and documents you import, capture or record.
- Files you move into a second space (the separate space opened by a second passcode).
- The break-in photos taken automatically after repeated failed unlock attempts.
- Your passcode, lock type, and app settings (theme, icon choice, sort order).
- Local logs about unlock attempts, needed to show you the break-in history.

**We do not receive any of the above.** There is no upload of vault content to us and no way for us to read, restore or decrypt it. Apart from a backup you start yourself or the automatic backup you enable (Section 7), there is no remote copy. If you delete the app, data stored on this device is deleted with it and cannot be recovered by us.

---

## 4. Permissions we request, and why

iOS asks for permission the first time a feature needs it. You can refuse any of them and still use the rest of the app.

| Permission | Why the app asks | What happens if you refuse |
|---|---|---|
| **Photo Library** | To import photos and videos into your vault, and to let you pick a folder cover | You can still use the camera and audio features |
| **Camera** | To take photos/videos directly into the vault, and to capture break-in photos | In-app camera and break-in capture are unavailable |
| **Microphone** | To record voice memos and audio inside the app | In-app recording is unavailable |
| **Local Network** | To run a temporary transfer page so a computer on the same Wi-Fi can send files to the app | Wi-Fi transfer is unavailable |
| **Face ID / Touch ID** | To unlock the vault without typing your passcode | You can still unlock with the passcode |
| **App Tracking Transparency** | To ask whether the app may use your advertising identifier for personalized ads | You still see ads, but non-personalized |

Face ID and Touch ID matching is performed by iOS. The app only receives a yes/no result and never sees your biometric data.

The app may request location access in one specific case: iOS attaches a location permission prompt to some camera flows. **The app does not collect, store or transmit your location.** You can safely choose "Don't Allow" and every feature keeps working.

---

## 5. Data collected by third-party services

The free version is supported by advertising and by aggregate usage statistics. These services are operated by Google and are the only parties that receive data from the app.

### 5.1 Google Firebase Analytics

- **Purpose:** understand which features are used, diagnose crashes and improve the app.
- **Data involved:** app version and build, device model, operating system version, language and region, app session events (for example: app opened, file imported, purchase screen shown), a pseudonymous app instance identifier, and coarse device signals.
- **Not involved:** the content of your vault, your files, your passcode, or your name.
- **Policy:** https://firebase.google.com/support/privacy

### 5.2 Google AdMob

- **Purpose:** display ads to users who have not purchased SPV PRO.
- **Data involved:** device identifiers (including the advertising identifier / IDFA **only if you allow tracking**), IP address (used by Google to approximate region), ad interaction events, and app-level diagnostic data.
- **Personalization:** if you decline the App Tracking Transparency prompt, ads are served without the advertising identifier. You can change this at any time in **iOS Settings → Privacy & Security → Tracking**. You can also limit ad personalization in your Google account at https://myadcenter.google.com.
- **Policy:** https://policies.google.com/technologies/ads

### 5.3 Apple

Apple processes App Store downloads, payments, subscriptions and crash reports under Apple's own privacy policy. Apple may also show you the app's product page and ratings. See https://www.apple.com/legal/privacy/.

### 5.4 What we do not do

We do not use any other analytics, attribution, heat-map, A/B testing or data-broker SDK. We do not sell, rent or share personal information with advertisers of our own, and we do not build profiles of individual users.

---

## 6. Purchases and subscriptions

Subscriptions and one-time purchases are handled entirely by Apple through In-App Purchase. We receive only:

- a confirmation that a purchase or subscription is active,
- the product identifier (for example, a monthly, yearly or lifetime plan),
- aggregate, non-identifying revenue reports from Apple.

We never receive your name, email, billing address or card number. Manage or cancel subscriptions in **iOS Settings → your Apple Account → Subscriptions**. Refunds are handled by Apple at https://reportaproblem.apple.com.

---

## 7. Backups and transfers you start yourself

Your vault is not backed up to us. When you choose to back up or transfer, the data goes **to a destination you configure**, not to us:

- **iCloud Drive backup built into SPV** — you can back up your vault to your own iCloud Drive, inside the app's private iCloud container. The backup is encrypted on your device with AES-256-GCM using a key derived from your backup password (PBKDF2-HMAC-SHA256, 200,000 rounds); we hold neither the key nor the data and cannot decrypt it. If you enable automatic backup, it runs at most once a day after changes.
- **WebDAV server** (for example, a NAS, a self-hosted server, or a cloud drive that offers WebDAV) — the files are sent to the address and account you entered. Credentials are stored in the iOS Keychain on your device.
- **Aliyun Drive** — if you connect your own Aliyun Drive account, files you select are sent to that account.
- **iCloud / device backup** — if iCloud Backup is enabled on your device and the app's data is included, Apple stores an encrypted copy under your Apple Account. You can exclude the app from iCloud Backup in **iOS Settings → your Apple Account → iCloud → Manage Account Storage**.
- **Local Wi-Fi or FTP transfer** — while the transfer page is open, a computer on the same network can read from and write to the app. The connection is limited to your local network and stops when you close the page.

Each destination is governed by its own privacy policy. You are responsible for choosing destinations you trust.

---

## 8. How long we keep data

- **Vault content and settings:** until you delete them in the app or delete the app. We hold no copy.
- **Analytics data:** retained by Google according to the retention settings of our Firebase project (currently 14 months for event data).
- **Advertising data:** retained by Google according to its advertising policies.
- **Purchase records:** held by Apple as the merchant of record.

---

## 9. Security

- Vault content is stored inside the app's sandbox, which iOS isolates from other apps and protects with iOS Data Protection and your device passcode.
- Access to the app is controlled by your passcode, and optionally by Face ID or Touch ID.
- We operate no server that stores your content, so there is no server-side copy to breach.
- Some features add a second layer: a separate space with its own passcode, and break-in photos of failed unlock attempts.

No method of storage is perfectly secure. If someone knows your device passcode, or has an unlocked device, they may be able to reach your content. **Keep your passcode private, keep iOS up to date, and turn on a device passcode with a short auto-lock.**

---

## 10. Your privacy rights

Depending on where you live, you may have the right to access, correct, delete, port or restrict the processing of your personal data, to object to processing, and to withdraw consent (for example, for personalized ads).

Because vault content never leaves your device, most requests are satisfied directly in the app:

- **Access / portability:** use the app's export and backup features.
- **Deletion:** delete items in the app, or delete the app to remove everything it stored.
- **Advertising choices:** change tracking permission in iOS Settings, or use https://myadcenter.google.com.
- **Analytics:** to request deletion of analytics data associated with your app instance, email us and we will forward the request to Google where technically possible.

**EEA/UK (GDPR):** we rely on legitimate interests for analytics and for serving non-personalized ads, and on your consent for personalized advertising and for any optional feature that sends data off your device. You may lodge a complaint with your local supervisory authority.

**California (CCPA/CPRA):** we do not sell or share personal information for cross-context behavioral advertising as those terms are defined by California law, except insofar as personalized ads are enabled with your consent. We do not use or disclose sensitive personal information for purposes beyond providing the app. You will not be discriminated against for exercising your rights.

**Other regions:** we honor equivalent requests from residents of any jurisdiction, to the extent required by applicable law.

---

## 11. Children's privacy

SPV is not directed to children under 13 (or under 16 in the EEA/UK). We do not knowingly collect personal information from children. The app has no account system, so we cannot identify a user's age. If you believe a child has used the app in a way that sent data to our analytics or advertising providers, contact us and we will take reasonable steps, including requesting deletion from those providers.

---

## 12. International transfers

We do not transfer your vault content anywhere. Data collected by Firebase and AdMob is processed by Google on servers located in various countries, including the United States, under Google's own safeguards (including standard contractual clauses where required).

---

## 13. Third-party links

The app and its App Store page may link to third-party sites (for example, a cloud storage provider's help page). We are not responsible for the privacy practices of those sites.

---

## 14. Changes to this policy

If we change how the app handles data, we will update this page and change the date at the top. Material changes will be noted in the app's release notes. Continuing to use the app after an update means you accept the updated policy.

---

## 15. Contact

Questions, requests or complaints about privacy:

**Email:** a26225737@gmail.com

We will respond within 7 days. If you are in the EEA/UK and are not satisfied with our response, you may complain to your local data protection authority.

---

*This policy is written to be read, not to hide behind. If anything here is unclear, ask us.*
