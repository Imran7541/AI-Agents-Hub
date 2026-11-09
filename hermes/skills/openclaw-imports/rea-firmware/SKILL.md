---
name: rea-firmware
description: Inspect and extract IoT, router, and embedded device firmware images, unpack compressed filesystems (SquashFS, CramFS, UBI), and recover files via Unblob and Binwalk.
---

# REA Firmware Reverse Engineering

Use this skill when analyzing raw firmware binaries (.bin, .img), IoT device ROMs, router updates, or recovering embedded Linux root filesystems.

## Superpowers & Engines
- **Unblob 26.6.4**: Advanced firmware extraction engine supporting 30+ compression and filesystem formats with Landlock sandboxing.
- **Binwalk**: Firmware signature and header region scanner.

## Primary Workflows & Tools

1. **Firmware Extraction**:
   - `extract_firmware`: Automatically identifies partitions, decompressors, and extracts the full embedded directory structure into a chosen directory.
     ```bash
     rea extract-firmware /path/to/firmware.bin /path/to/output_directory
     ```

2. **Region & Header Inspection**:
   - `inspect_firmware_regions`: Scans headers and identifies offset locations of bootloaders (U-Boot), Linux kernels, and rootfs partitions without extracting.
     ```bash
     rea inspect-firmware-regions /path/to/firmware.bin
     ```

3. **Follow-up Binary Analysis**:
   - Once files are extracted, take any discovered ELF binary or shared library and feed it directly into `rea-binary` for Ghidra decompilation!

## Best Practices
- Always provide an absolute path for both the firmware file and a new, clean output directory for extracted files.
