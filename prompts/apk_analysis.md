## APK Security Analysis Rubric
Report findings ordered by severity (**High** / **Medium** / **Low** / **Info**), citing exact component, class, method, or file evidence:
1. **Identity & Posture**: Package, SHA-256, `minSdk`/`targetSdk`, debuggable/allowBackup/testOnly flags, split APKs/ABIs.
2. **Attack Surface**: Exported Activities/Services/Receivers/Providers lacking permission guards; deep links and intent-filter validation; FileProvider paths.
3. **Network Security**: `usesCleartextTraffic`, `network_security_config.xml`, custom TrustManagers/HostnameVerifiers, WebView JS/file access.
4. **Data & Crypto**: World-readable storage, insecure SharedPreferences, hardcoded keys/tokens (leads only—never print secrets), weak algorithms.
5. **Coverage & Limits**: Clearly list what was checked vs what was not checked (e.g., native `.so`, obfuscated code, dynamic runtime, server-side logic). Heuristic regex hits are leads, not proof.
