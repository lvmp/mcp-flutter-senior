# Flutter Deployment Guide - Senior Developer

## 📱 Platform-Specific Deployment

---

## Android Deployment (Google Play Store)

### 1. Prepare App for Release

#### Update App Configuration

```yaml
# pubspec.yaml
name: your_app_name
version: 1.0.0+1  # version+buildNumber
```

#### Configure App Signing

```bash
# Generate keystore
keytool -genkey -v -keystore ~/upload-keystore.jks \
  -keyalg RSA -keysize 2048 -validity 10000 \
  -alias upload
```

#### Create `android/key.properties`

```properties
storePassword=your_store_password
keyPassword=your_key_password
keyAlias=upload
storeFile=/path/to/upload-keystore.jks
```

#### Configure `android/app/build.gradle`

```gradle
def keystoreProperties = new Properties()
def keystorePropertiesFile = rootProject.file('key.properties')
if (keystorePropertiesFile.exists()) {
    keystoreProperties.load(new FileInputStream(keystorePropertiesFile))
}

android {
    defaultConfig {
        applicationId "com.yourcompany.appname"
        minSdkVersion 21
        targetSdkVersion 34
        versionCode 1
        versionName "1.0.0"
    }
    
    signingConfigs {
        release {
            keyAlias keystoreProperties['keyAlias']
            keyPassword keystoreProperties['keyPassword']
            storeFile keystoreProperties['storeFile'] ? file(keystoreProperties['storeFile']) : null
            storePassword keystoreProperties['storePassword']
        }
    }
    
    buildTypes {
        release {
            signingConfig signingConfigs.release
            minifyEnabled true
            shrinkResources true
            proguardFiles getDefaultProguardFile('proguard-android.txt'), 'proguard-rules.pro'
        }
    }
}
```

### 2. Build Release APK/AAB

```bash
# Build App Bundle (recommended for Play Store)
flutter build appbundle --release

# Build APK
flutter build apk --release --split-per-abi
```

### 3. Optimize Build

#### Enable R8/ProGuard

```
# android/app/proguard-rules.pro
-keep class io.flutter.app.** { *; }
-keep class io.flutter.plugin.** { *; }
-keep class io.flutter.util.** { *; }
-keep class io.flutter.view.** { *; }
-keep class io.flutter.** { *; }
-keep class io.flutter.plugins.** { *; }
```

### 4. Prepare for Play Store

- Create app listing with screenshots
- Fill app description and details
- Set content rating
- Upload AAB to Play Console
- Configure pricing & distribution

---

## iOS Deployment (App Store)

### 1. Configure Xcode Project

```bash
open ios/Runner.xcworkspace
```

#### Update Info.plist

```xml
<key>CFBundleDisplayName</key>
<string>Your App Name</string>
<key>CFBundleShortVersionString</key>
<string>1.0.0</string>
<key>CFBundleVersion</key>
<string>1</string>
```

### 2. Configure Signing

1. Open Xcode → Runner → Signing & Capabilities
2. Select your Team
3. Configure Bundle Identifier (e.g., `com.yourcompany.appname`)
4. Enable Automatic Signing

### 3. Build for Release

```bash
# Build iOS app
flutter build ios --release

# Or build IPA directly
flutter build ipa --release
```

### 4. Upload to App Store Connect

#### Using Xcode

1. Product → Archive
2. Wait for archive to complete
3. Window → Organizer
4. Select archive → Distribute App
5. Choose App Store Connect → Upload

#### Using Transporter

1. Open Transporter app
2. Drag and drop `.ipa` file
3. Click Deliver

### 5. App Store Submission Checklist

- [ ] App screenshots (all required sizes)
- [ ] App preview video (optional but recommended)
- [ ] App description
- [ ] Keywords
- [ ] Support URL
- [ ] Privacy policy URL
- [ ] Age rating
- [ ] In-app purchases configured
- [ ] TestFlight testing completed

---

## Build Flavors & Environments

### Configure Multiple Environments (Dev, Staging, Prod)

#### 1. Create Flavor Configuration

```dart
// lib/config/app_config.dart
enum Environment { dev, staging, production }

class AppConfig {
  final Environment environment;
  final String apiBaseUrl;
  final String appName;
  
  AppConfig({
    required this.environment,
    required this.apiBaseUrl,
    required this.appName,
  });
  
  static AppConfig dev = AppConfig(
    environment: Environment.dev,
    apiBaseUrl: 'https://dev-api.example.com',
    appName: 'MyApp Dev',
  );
  
  static AppConfig prod = AppConfig(
    environment: Environment.production,
    apiBaseUrl: 'https://api.example.com',
    appName: 'MyApp',
  );
}
```

#### 2. Android Flavors

```gradle
// android/app/build.gradle
android {
    flavorDimensions "environment"
    
    productFlavors {
        dev {
            dimension "environment"
            applicationIdSuffix ".dev"
            versionNameSuffix "-dev"
            resValue "string", "app_name", "MyApp Dev"
        }
        
        prod {
            dimension "environment"
            resValue "string", "app_name", "MyApp"
        }
    }
}
```

#### 3. iOS Schemes (Xcode)

1. Duplicate Runner scheme → Rename to "Dev"
2. Edit scheme → Build Configuration → Debug/Release

#### 4. Build with Flavors

```bash
# Android
flutter build apk --flavor dev --release
flutter build apk --flavor prod --release

# iOS
flutter build ios --flavor dev --release
flutter build ios --flavor prod --release
```

---

## CI/CD Automation

### GitHub Actions

```yaml
# .github/workflows/deploy.yml
name: Deploy to Stores

on:
  push:
    tags:
      - 'v*'

jobs:
  build-android:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - uses: subosito/flutter-action@v2
        with:
          flutter-version: '3.19.0'
      
      - name: Decode keystore
        run: echo "${{ secrets.KEYSTORE_BASE64 }}" | base64 -d > android/app/upload-keystore.jks
      
      - name: Create key.properties
        run: |
          echo "storePassword=${{ secrets.STORE_PASSWORD }}" > android/key.properties
          echo "keyPassword=${{ secrets.KEY_PASSWORD }}" >> android/key.properties
          echo "keyAlias=upload" >> android/key.properties
          echo "storeFile=upload-keystore.jks" >> android/key.properties
      
      - name: Build AAB
        run: flutter build appbundle --release
      
      - name: Upload to Play Store
        uses: r0adkll/upload-google-play@v1
        with:
          serviceAccountJsonPlainText: ${{ secrets.PLAY_STORE_JSON }}
          packageName: com.yourcompany.app
          releaseFiles: build/app/outputs/bundle/release/app-release.aab
          track: production

  build-ios:
    runs-on: macos-latest
    steps:
      - uses: actions/checkout@v3
      
      - uses: subosito/flutter-action@v2
        with:
          flutter-version: '3.19.0'
      
      - name: Install Apple Certificate
        uses: apple-actions/import-codesign-certs@v1
        with:
          p12-file-base64: ${{ secrets.CERTIFICATES_P12 }}
          p12-password: ${{ secrets.CERTIFICATES_PASSWORD }}
      
      - name: Install Provisioning Profile
        run: |
          echo "${{ secrets.PROVISIONING_PROFILE }}" | base64 -d > profile.mobileprovision
          mkdir -p ~/Library/MobileDevice/Provisioning\ Profiles
          cp profile.mobileprovision ~/Library/MobileDevice/Provisioning\ Profiles/
      
      - name: Build IPA
        run: flutter build ipa --release --export-options-plist=ios/ExportOptions.plist
      
      - name: Upload to TestFlight
        uses: apple-actions/upload-testflight-build@v1
        with:
          app-path: build/ios/ipa/your_app.ipa
          issuer-id: ${{ secrets.APPSTORE_ISSUER_ID }}
          api-key-id: ${{ secrets.APPSTORE_API_KEY_ID }}
          api-private-key: ${{ secrets.APPSTORE_API_PRIVATE_KEY }}
```

### GitLab CI

```yaml
# .gitlab-ci.yml
stages:
  - build
  - deploy

build-android:
  stage: build
  image: cirrusci/flutter:stable
  script:
    - flutter pub get
    - flutter build appbundle --release
  artifacts:
    paths:
      - build/app/outputs/bundle/release/app-release.aab
  only:
    - tags

deploy-android:
  stage: deploy
  dependencies:
    - build-android
  script:
    - fastlane android deploy
  only:
    - tags
```

---

## Fastlane (Automation Tool)

### Installation

```bash
# Install Fastlane
sudo gem install fastlane -NV

# Initialize Fastlane
cd android && fastlane init
cd ios && fastlane init
```

### Android Fastfile

```ruby
# android/fastlane/Fastfile
default_platform(:android)

platform :android do
  desc "Deploy to Play Store"
  lane :deploy do
    gradle(
      task: "bundle",
      build_type: "Release"
    )
    
    upload_to_play_store(
      track: 'production',
      aab: '../build/app/outputs/bundle/release/app-release.aab'
    )
  end
  
  desc "Deploy to Beta"
  lane :beta do
    gradle(task: "bundle", build_type: "Release")
    upload_to_play_store(track: 'beta')
  end
end
```

### iOS Fastfile

```ruby
# ios/fastlane/Fastfile
default_platform(:ios)

platform :ios do
  desc "Push to TestFlight"
  lane :beta do
    build_app(
      workspace: "Runner.xcworkspace",
      scheme: "Runner",
      export_method: "app-store"
    )
    
    upload_to_testflight(
      skip_waiting_for_build_processing: true
    )
  end
  
  desc "Deploy to App Store"
  lane :release do
    build_app(workspace: "Runner.xcworkspace", scheme: "Runner")
    upload_to_app_store(
      submit_for_review: true,
      automatic_release: true
    )
  end
end
```

---

## App Versioning Best Practices

### Semantic Versioning

```
MAJOR.MINOR.PATCH+BUILD

Example: 1.2.3+45
- 1 = Major version (breaking changes)
- 2 = Minor version (new features)
- 3 = Patch version (bug fixes)
- 45 = Build number
```

### Update Version

```yaml
# pubspec.yaml
version: 1.2.3+45
```

### Automated Versioning

```bash
# Bump version script
#!/bin/bash
VERSION=$(grep 'version:' pubspec.yaml | sed 's/version: //')
IFS='+' read -ra PARTS <<< "$VERSION"
BUILD=$((${PARTS[1]} + 1))
NEW_VERSION="${PARTS[0]}+$BUILD"

sed -i "s/version: .*/version: $NEW_VERSION/" pubspec.yaml
echo "Updated to version $NEW_VERSION"
```

---

## Code Signing Best Practices

### Android
1. **Never commit keystore** to version control
2. Use environment variables for passwords
3. Keep separate keystores for dev/prod
4. Backup keystore securely
5. Use Play App Signing (recommended)

### iOS
1. Use Automatic Signing for development
2. Manual Signing for production
3. Store certificates in CI/CD secrets
4. Use match (Fastlane) for team certificate management

---

## Pre-Release Checklist

- [ ] All tests passing
- [ ] No debug prints or logs
- [ ] App icons for all sizes
- [ ] Launch screens configured
- [ ] Privacy policy updated
- [ ] Terms of service updated
- [ ] Analytics configured
- [ ] Crash reporting enabled
- [ ] App permissions documented
- [ ] Performance tested on multiple devices
- [ ] Accessibility tested
- [ ] Localization completed
- [ ] Version numbers updated

---

## Post-Release Monitoring

### Crash Reporting
```dart
// Firebase Crashlytics
FlutterError.onError = FirebaseCrashlytics.instance.recordFlutterFatalError;

// Sentry
await SentryFlutter.init(
  (options) => options.dsn = 'YOUR_DSN',
  appRunner: () => runApp(MyApp()),
);
```

### Analytics
```dart
// Firebase Analytics
FirebaseAnalytics analytics = FirebaseAnalytics.instance;
await analytics.logEvent(name: 'app_open');
```

---

**Pro Tip**: Automate everything! Manual deployments are error-prone. Use CI/CD pipelines for consistent, reliable releases.
