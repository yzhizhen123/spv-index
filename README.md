# SPV - Private Photo Vault

**Two passwords. Two worlds.**

A private photo vault for iPhone and iPad. One password opens an everyday gallery; a second password opens a completely separate hidden space. If someone asks to see your photos, hand over the first one and nothing looks out of place.

[Download on the App Store](https://apps.apple.com/app/id6751084207)

---

## What SPV can lock

- Photos, videos, audio, voice recordings and files
- Import from Photos and delete the originals, or record a voice memo directly into the vault
- Two passwords: an everyday space and a hidden second space
- Intruder camera: after several wrong attempts, SPV quietly takes a photo with the front camera so you can review who tried later (PRO)
- 6/8-digit and drawing passcodes, folder passcodes, Face ID
- Disguise app icons, face-down emergency hide, auto-open on launch
- Optional iCloud backup so your vault survives a device change, plus direct old-iPhone-to-new-iPhone migration
- 15 languages

## Pricing

Free to download, with ads and some actions asking you to watch a reward video. PRO removes ads and reward videos and unlocks dual-password space, 6/8-digit and drawing passcodes, folder passcodes, custom icons, auto-open on launch, and the intruder list.

$3.99/month · US$16.99/year · $59.99 once. Manage or cancel in iOS Settings.

## Links

| Purpose | URL |
|---|---|
| App Store | https://apps.apple.com/app/id6751084207 |
| Product page | https://yzhizhen123.github.io/spv-index/ |
| Privacy Policy | https://yzhizhen123.github.io/spv-index/privacy-policy.html |
| Terms of Use / EULA | https://yzhizhen123.github.io/spv-index/terms-of-use.html |

## FAQ

**Q: How is a second space different from a locked album?**  
A: A locked album has one password. SPV has two: one opens an everyday gallery, the other opens a completely separate hidden space. If someone asks to see your photos, you unlock the first one and nothing looks out of place.

**Q: What happens if someone guesses my password?**  
A: After several wrong attempts, SPV takes a photo with the front camera. You can review those attempts later in the app (PRO feature). No notification is sent, so it stays discreet.

**Q: Where are my files stored?**  
A: On your iPhone or iPad, protected by your passcode and Face ID. You can also enable iCloud backup so your vault survives a device change, and migrate directly from an old iPhone to a new one.

**Q: Can I hide the app itself?**  
A: You can change the app icon to one of several neutral looks, and flip your phone face down to hide the vault instantly.

**Q: Is it free?**  
A: Yes — free with ads and optional reward videos. PRO removes them and unlocks the extra tools listed above.

## Feedback

Built by one independent developer. Bugs, questions and feature ideas are welcome via GitHub Issues or `a26225737@gmail.com`.

---

## Developer notes

This repository is hosted on GitHub Pages from `main` (root). `index.html` reads its 15-language copy from `assets/i18n.js` and `assets/i18n-rest.js`; `privacy-policy.html` and `terms-of-use.html` are the multilingual legal pages.

- Update product-page copy in the `i18n` files, keeping each language array aligned with `SPV_I18N_KEYS` (69 items).
- `工具-md转html.py` regenerates `privacy-policy.html` and `terms-of-use.html` from the English `.md` sources only. **It overwrites the 15-language HTML files with a single-language version** — only use it when you intend to regenerate both, and restore the multilingual pages afterwards if needed.
- Keep store links on `https://apps.apple.com/app/id6751084207`.
