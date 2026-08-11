# Imperial Helpers Mobile App

Expo React Native mobile app for the Pocket Diagnostics / Imperial Helpers experience from Lovable.

## What is included

- Mobile-first app UI matching the website content, color theme, and rounded card design.
- Google Play-ready Android metadata in `app.json`.
- Production EAS build profile that outputs an Android App Bundle (`.aab`) for Play Console upload.
- Preview EAS build profile that outputs an installable Android APK for device testing.
- App icon, adaptive icon, splash image, and favicon generated from the provided pulse logo direction. Binary PNG files are generated locally so PR diffs stay text-only.
- Google Play listing copy in `store-listing/google-play/README.md`.

## Build the uploadable Google Play file

The Play Console requires an Android App Bundle (`.aab`) for new apps. Run:

```bash
python3 scripts/generate-assets.py
npm install
npx eas login
npm run build:android:aab
```

When the EAS build finishes, download the generated `.aab` from the build URL and upload it to Google Play Console.

## Build a test APK

```bash
python3 scripts/generate-assets.py
npm install
npx eas login
npm run build:android:apk
```

Use the generated `.apk` only for internal device testing. Upload the `.aab` from the production profile to Google Play.

## Validate locally

```bash
npm run typecheck
```

## Create a local test ZIP

If you want to move the complete source package to your machine, run:

```bash
./scripts/create-test-zip.sh
```

This creates `imperial-helpers-mobile-app.zip` with the source code, generated image assets, Play Store listing copy, and build scripts.
