<p align="center">
  <img src="assets/logo.png" alt="Flutter Map Ipad logo" width="180">
</p>

# flutter_map_ipad

## Google Maps API key

The key is not stored in the repo. It is injected at build time:

1. `cp ipad_map_app/ios/Flutter/Secrets.xcconfig.example ipad_map_app/ios/Flutter/Secrets.xcconfig`
2. Set `GMS_API_KEY` in `Secrets.xcconfig` (gitignored).
3. `Info.plist` exposes it as `GMSApiKey`; `AppDelegate.swift` reads it and fails fast if it is missing.

In Google Cloud Console, restrict the key to "iOS apps" with this app's bundle ID (`PRODUCT_BUNDLE_IDENTIFIER`).
