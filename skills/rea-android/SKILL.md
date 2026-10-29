---
name: rea-android
description: Reverse engineer Android APKs, decode resources, decompile Java/Kotlin code, trace activities/methods, and manage devices via JADX, Apktool, and ADB.
---

# REA Android Reverse Engineering

Use this skill when analyzing Android application packages (.apk, .aar), AndroidManifest.xml, compiled dex bytecode, resources, or interacting with connected Android devices/emulators.

## Superpowers & Engines
- **JADX Headless MCP 0.7.1**: Decompiles Java/Kotlin classes, methods, and call references.
- **Apktool 3.0.3**: Decodes binary XML resources, strings, layouts, and `AndroidManifest.xml`.
- **ADB 37.0.1**: Lists attached devices, pulls packages, starts activities, reads logcat.

## Primary Workflows & Tools

1. **APK Code Decompilation & Class Discovery**:
   - `inspect_android_package`: Generates package summary, declared permissions, components, and class counts.
     ```json
     {"path": "/absolute/path/to/app.apk", "detail": "summary"}
     ```
   - `search_android_classes`: Searches classes or lists all classes in the APK.
   - `inspect_android_class`: Decompiles a specific Java/Kotlin class into human-readable source.
   - `inspect_android_method`: Inspects specific method implementations, decompiled bytecode, and parameters.
   - `trace_android_references`: Traces incoming callers and references to sensitive classes/methods.

2. **Resource & Manifest Decoding**:
   - `decode_android_resources`: Uses Apktool to decode `AndroidManifest.xml`, resource tables, drawables, and strings.
     ```bash
     rea decode-android-resources /path/to/app.apk /path/to/output_dir
     ```

3. **Live Device & APK Extraction**:
   - `list_adb_devices`: Checks connected hardware devices or emulators.
   - `pull_adb_package`: Pulls installed APK sets directly from a connected device.
   - `read_adb_logcat`: Bounded runtime log inspection for debugging application events.

## Best Practices
- Always supply an absolute path to the `.apk` target.
- Work summary-first: inspect package declarations before decompiling large method bodies.
