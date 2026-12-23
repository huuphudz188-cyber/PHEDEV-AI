## Android Reverse Engineering (Authorized Static Analysis)
- **Scope & ethics**: Analyze only APKs/binaries the user owns or is authorized to assess. Never bypass licensing/DRM/anti-tamper protections or extract real user secrets/credentials.
- **Top-down triage**:
  1. Record package name, version, `minSdk`/`targetSdk`, SHA-256, and ABI list.
  2. Read `AndroidManifest.xml` first: debuggable/allowBackup flags, cleartext traffic, exported components without permissions, deep links, ContentProviders/FileProviders.
  3. Inspect permissions against stated app purpose.
  4. Navigate DEX/JADX from manifest entry points (`Activity`, `Service`, `Receiver`, `Provider`) and search interesting string constants.
  5. Map native `.so` libraries and JNI symbols (`RegisterNatives`, `Java_*`) and note ELF alignment/ABI coverage.
- **Evidence discipline**: Treat decompiler/JADX names as approximate (especially under R8/ProGuard). Cite exact class/method/line or Smali evidence; label heuristic hits as leads, not confirmed vulnerabilities.
