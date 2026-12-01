# RC tools

**Small, fast, no-nonsense Windows tools by Rich Champagne.**

Most of the RC tools are written in **pure x64 assembly (NASM)**. There's no C runtime, no .NET, no Python and no DLLs beyond the ones Windows already has, and nothing to install. Each tool is a single `.exe` measured in kilobytes, not megabytes, and runs as fast as the disk and the CPU allow.

| Tool | What it does | Written in |
|---|---|---|
| [**RCmux**](#rcmux) | Matroska / MP4 / M2TS remuxer and track editor | x64 assembly |
| [**RCsum**](#rcsum) | File hashing, checking and duplicate killer | x64 assembly |
| [**RCcopy**](#rccopy) | Multithreaded file copier and mover | x64 assembly |
| [**RCdel**](#rcdel) | File and folder deleter | x64 assembly |
| [**RClnk**](#rclnk) | Shortcut (.lnk) maker | x64 assembly |
| [**RCflac**](#rcflac) | FLAC re-encoder with its own FLAC codec | x64 assembly |
| [**RCseek**](#rcseek) | Soulseek client | C, native Win32 |

### What the command-line tools share

- **One file, no dependencies.** Copy the `.exe` anywhere and run it.
- **Any file name works:** spaces, `% & ! ^ [ ] ( )`, apostrophes and full Unicode.
- **Nothing is case-sensitive.** Matching, sorting and comparing all ignore case.
- **Switches go anywhere:** `rccopy /e /f source dest` and `rccopy source dest /e /f` both work. In RClnk they go before the target, because everything after it becomes the shortcut's arguments.
- **A consistent color scheme,** with a slim cyan progress bar. `/w` turns all of it white.
- **Clean stops:** `q` or `Ctrl+C` stops at once, deletes any half-written output, keeps what's finished, and exits with errorlevel 3.
- **Real errorlevels** for scripts (`0` = ok, and every failure has its own number, listed in `/?`).
- **No log files** unless you ask for one.
- **Help in color** with `/?`.

---

## RCmux

**Remuxes and edits Matroska, MP4 and M2TS at full disk speed. No transcoding.**

RCmux rewrites video files without touching a single frame. It cleans them up, drops the tracks you don't want, adds subtitle files, and converts MP4 and Blu-ray/TV transport streams to MKV. It does all of this with its own Matroska writer, **rcebml ('First Light')**, written from scratch in assembly.

- **117 KB**, about 14,000 lines of hand-written x64 assembly.
- **Faster than mkvmerge** in testing: an 805 MB transport stream took 3.2 s against mkvmerge's 4.0 s.
- **Packet-identical** to mkvmerge on the TS/M2TS test files (H.264, HEVC, MPEG-2, AAC, AC-3, E-AC-3, DTS-HD, TrueHD, MP3 and PGS): every packet has the same bytes, and decoding gives identical frames and audio.

**Reads**
- **Matroska / WebM:** `.mkv` `.mka` `.mks` `.mk3d` `.webm`
- **MP4 / QuickTime:** `.mp4` `.m4v` `.m4a` `.mov`, including fragmented MP4, edit lists, Dolby Vision and HDR10 metadata
- **MPEG-TS / Blu-ray M2TS:** `.ts` `.m2ts` `.mts`, including Dolby Vision and HDR10 metadata
- **Video:** H.264, HEVC, AV1, VP9, VP8, MPEG-2, MPEG-4
- **Audio:** AAC, AC-3, E-AC-3, DTS / DTS-HD, TrueHD, FLAC, ALAC, Opus, MP3, MP2, LPCM
- **Subtitles:** SRT, ASS/SSA, WebVTT, PGS, MP4 timed text

**Dolby Vision and HDR**
- **Dolby Vision goes through untouched:** the RPU in every frame, the enhancement layer of profile 7 MKV and MP4 files, and the Dolby Vision configuration record, so players and TVs still switch into Dolby Vision mode.
- **MP4 Dolby Vision** (`dvcC` / `dvvC` / `dvwC`) is converted into Matroska's Dolby Vision block addition mapping.
- **HDR10** color data, mastering display and content light levels are kept, and HDR10+ metadata inside the video stream passes through untouched.
- **The info view shows it at a glance,** for example `HEVC  3840x2160  23.976 fps  10-bit  HDR10  DV 8.1  dvhe.08.06  BL+RPU`.
- **TS/M2TS Dolby Vision** is read from the stream's Dolby Vision descriptor, and HDR10 color, mastering display and light levels straight from the video stream. Single-layer files (profile 8, as from streaming and TV) come through complete. On UHD Blu-ray profile 7 discs the enhancement layer sits on its own PID and isn't merged in yet, so those come out as the base layer plus RPU.

**Does**
- **Info view:** `rcmux movie.mkv` shows the container, size, duration, title and writing app, plus every track grouped as video, audio and subtitles, with codec, resolution, frame rate, bit depth, channels, language and flags. Non-English tracks are flagged in red.
- **Atmos and DTS-HD spotted from the audio itself:** the container only says E-AC-3, TrueHD or DTS, so RCmux reads the first frame of each of those tracks and shows `E-AC-3 Atmos`, `TrueHD Atmos`, `DTS:X`, `DTS-HD MA`, `DTS-HD HRA` or `DTS Express`. It takes one small read per track, so the info view stays instant.
- **Drop tracks right from the info view:** `a2 s3`, ranges like `s2-s20`, or `e` to drop everything that isn't English.
- **One of each, the best one:** the info view marks every track that isn't the best of its kind with a `-` after its number (`a2-`) and shows it in dark gray, and typing `-` (or `/d -`) drops them all. Audio is ranked by codec (TrueHD Atmos, DTS:X, TrueHD, DTS-HD MA, lossless, DTS-HD HRA, E-AC-3 Atmos, E-AC-3, DTS, AC-3, Opus, AAC) and then channels. For subtitles, SRT with SDH beats SDH in any other format, which beats plain SRT, then PGS; forced-only tracks win only when there's nothing else. English or `und` always comes first.
- **SDH is spotted** from the hearing-impaired flag or "SDH", "CC" or "hearing" in the track name, for picking the best subtitle. Like every other flag except default, it isn't written to the output.
- **A guard against dropping the last audio or video track** by accident.
- **Default cleanup:**
  - strips track names, tags, chapters and attachments
  - titles the file by its name
  - writes BCP 47 languages (`en`, `fr`, `de`)
  - converts ASS, SSA and WebVTT subtitles to SRT
  - orders tracks video, audio, subtitles, with the first of each as default
  - builds a fresh seek index
  - keeps codec data, HDR and Dolby Vision intact

  `/k` leaves everything as it is.
- **In-place remux with `/o`:** the original is replaced only after a successful write.
- **Up-to-date check:** files already written by the current rcebml are skipped. `/f` forces a remux anyway.
- **Subtitle files beside the source go in:** `name.srt`, `.ass`, `.ssa`, `.vtt`, `.sup`, and tagged ones like `name.en.forced.srt` or `name.English.sdh.srt`. They're deleted once the remux succeeds.
- **MP4, MOV and M2TS become MKV** next to the original, and the original is removed once the remux succeeds.
- **Batches** with wildcards and several masks, a summary with totals and speed, `p` to pause between files, and `/h:command` to run your own header script before each file.

```
rcmux [/d list] [/f] [/h:command] [/k] [/o] [/t title] [/w]
      source [...] [destination]
```

---

## RCsum

**Fast file hashing: checksums, checking and duplicate finding.**

- **xxHash64** by default for raw speed, or **SHA-256** with `/s`.
- **Multithreaded** with automatic tuning: up to 64 threads on SSDs and network drives, and one thread on hard drives so they don't thrash.
- **sha256sum-compatible lists**, both writing and checking (`/c`).
- **Duplicate finder** (`/d`): it groups files by size first and only hashes candidates, then shows the biggest duplicates first.
- **Duplicate killer** (`/x`): it keeps the first copy in the order you give the folders. xxHash64 matches are **checked byte by byte** before anything is deleted, so a hash collision can never cost you a file.
- Never hashes its own output file.
- **55 KB.**

```
rcsum [/c list] [/d] [/e] [/mt:n] [/s] [/w] [/x] source [source ...]
```

---

## RCcopy

**Multithreaded file copier and mover.**

- **Auto-tuned threads** (`/mt:n`, 1–64).
- Copies **only what changed** by default; `/f` forces a full overwrite.
- **Subfolders** with `/e`, or `/ee` to skip empty folders.
- **Moves** with `/m`, which renames instantly when the move stays on the same drive.
- **Keep both** with `/k`, which saves a second copy as `name (2).ext`.
- **Mirror** with `/w`, which clears what the copy covers first.
- **Join** several sources into one file with `/j`.
- **Exclusions** with wildcards (`/x:name`, repeatable). Excluded items are protected from `/w` too.
- **Quiet modes** with letters picking what to show: `/q`, `/qe`, `/qp`, `/qs` …
- **SMB compression** for network copies (`/compress`).
- Switches combine: `/mf` = `/m /f`.

---

## RCdel

**File and folder deleter.**

- **Wildcards**, and whole folders with everything in them, in one call. It replaces `del` and `rd /s /q`.
- **Silent by default;** `/v` lists what was deleted.
- **Recycle Bin** with `/r`; a permanent delete stays the default.

---

## RClnk

**Shortcut (.lnk) maker from the command line.**

- Sets the target, arguments, start folder, icon and comment in one line.
- Opens the program minimized (`/min`) or maximized (`/max`).
- Chooses where the shortcut goes with `/o file.lnk`.
- Arguments are kept exactly as typed, quotes included.
- A missing icon fails visibly instead of quietly falling back.

---

## RCflac

**FLAC re-encoder with its own FLAC codec written in assembly.**

- **No flac.exe and no libFLAC.** The encoder and decoder are written from scratch in NASM.
- **Maximum compression** by default: the equivalent of `-8 -e -p`, with a full search.
- **WAV → FLAC**, and **FLAC → WAV** with `/x`.
- **Quiet modes** that work the same as RCcopy's (`/q` plus letters).
- **Clear results:** names turn bright green when done, dark green when already up to date, and red when bad.

---

## RCseek

**A fast Soulseek client.**

- Written in **C with the native Win32 GUI**: no frameworks and no web views.
- Search and download, sharing and uploads, browsing a user's files, and chat and rooms.
- Shows how long each transfer took, right-click user info, and columns that size themselves.

---

## License

Copyright (c) 2026 Rich Champagne. All rights reserved.

**Free to share:** copy the tools and pass them around as much as you like, as long as they stay unmodified and free.

The source code isn't public. Selling, modifying or reverse engineering the tools isn't allowed without written permission.
