# RC tools

**Small, fast, no-nonsense Windows tools by Rich Champagne.**

Most of the RC tools are written in **pure x64 assembly (NASM)**. There's no C runtime, no .NET, no Python and no DLLs beyond the ones Windows already has, and nothing to install. Each tool is a single `.exe` measured in kilobytes, not megabytes, and runs as fast as the disk and the CPU allow.

| Tool | What it does | Written in |
|---|---|---|
| [**RCmux**](#rcmux) | Matroska / MP4 / M2TS remuxer and track editor | x64 assembly |
| [**RCsum**](#rcsum) | File hashing, checking and duplicate killer | x64 assembly |
| [**RCcopy**](#rccopy) | Multithreaded file copier and mover | x64 assembly |
| [**RCdel**](#rcdel) | Multithreaded file and folder deleter | x64 assembly |
| [**RClnk**](#rclnk) | Shortcut (.lnk) maker | x64 assembly |
| [**RCflac**](#rcflac) | FLAC encoder / re-encoder with its own FLAC codec | x64 assembly |
| [**RCseek**](#rcseek) | Soulseek client | C, native Win32 |

RCrd, the old folder remover, is retired: RCdel does its job now.

### What the command-line tools share

- **One file, no dependencies.** Copy the `.exe` anywhere and run it.
- **Any file name works:** spaces, `% & ! ^ [ ] ( )`, apostrophes and full Unicode.
- **Nothing is case-sensitive.** Matching, sorting and comparing all ignore case.
- **Switches go anywhere:** `rccopy /e /f source dest` and `rccopy source dest /e /f` both work. In RClnk they go before the target, because everything after it becomes the shortcut's arguments.
- **Switches combine:** `/mf` = `/m /f`, with `/q` and its letters last (`/mqes` = `/m /qes`).
- **A consistent color scheme,** with a slim cyan progress bar. `/w` turns all of it white.
- **Clean stops:** `q` or `Ctrl+C` stops at once, deletes any half-written output, keeps what's finished, and exits with errorlevel 3.
- **Real errorlevels** for scripts (`0` = ok, and every failure has its own number, listed in `/?`).
- **No log files** unless you ask for one with `/l`.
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
- **Tracks fixed on their own:** a remux keeps the best track of each kind and drops the rest, with no questions asked. Only when it can't tell, for example two tracks just as good or no English audio, does it show the file and wait for you: `a2 s3`, ranges like `s2-s20`, `e` for everything not English, `-` for the marked ones, `left` / `right` / `down` / `up` to turn the video, `r` to keep all. `/a` keeps every track, and `/p` asks after the info view.
- **One of each, the best one:** the info view marks every track that isn't the best of its kind with a `-` after its number (`a2-`) and shows it in dark gray. Commentary and audio description tracks lose to the main track. Audio is ranked by codec (TrueHD Atmos, DTS:X, TrueHD, DTS-HD MA, lossless, DTS-HD HRA, E-AC-3 Atmos, E-AC-3, DTS, AC-3, Opus, AAC) and then channels. For subtitles, SRT with SDH beats SDH in any other format, which beats plain SRT, then PGS; forced-only tracks win only when there's nothing else. English or `und` always comes first.
- **SDH is spotted** from the hearing-impaired flag or "SDH", "CC" or "hearing" in the track name, for picking the best subtitle. Like every other flag except default, it isn't written to the output.
- **A guard against dropping the last video, audio or English subtitle track** by accident. Subtitles that are all in other languages can all go, and a file with no subtitles may lose all its video or all its audio, to make an audio-only or a silent file.
- **Lossless rotation** with `/r:left`, `/r:right`, `/r:down` (180°) or `/r:up` (none). Not a single frame is re-encoded: RCmux sets Matroska's rotation flag, which players such as MPC-BE, mpv and anything built on FFmpeg follow. It turns from how the video plays now, and the info view shows `rotated left`, `rotated right` or `upside down`. Phone videos keep their rotation when MP4 becomes MKV.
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
- **Up-to-date check:** files already written by the current rcebml, still clean (no chapters, attachments, tags, track names or flags other than default) and titled by their file name are skipped. `/f` forces a remux anyway.
- **Subtitle files beside the source go in:** `name.srt`, `.ass`, `.ssa`, `.vtt`, `.sup`, and tagged ones like `name.en.forced.srt` or `name.English.sdh.srt`. They're deleted once the remux succeeds.
- **MP4, MOV and M2TS become MKV** next to the original, and the original is removed once the remux succeeds. `/m` (Matroska only) makes wildcards skip them.
- **Batches** with wildcards and several masks, a summary with totals and speed, `p` to pause between files, and `/h:command` to run your own header script before each file.

```
rcmux [/a] [/d list] [/f] [/h:command] [/k] [/m] [/o] [/p] [/r:dir]
      [/t title] [/w] source [...] [destination]
```

---

## RCsum

**Fast file hashing: checksums, checking and duplicate finding.**

- **xxHash64** by default for raw speed, or **SHA-256** with `/s`.
- **Multithreaded** with automatic tuning: up to 64 threads on SSDs and network drives, and one thread on hard drives so they don't thrash.
- **sha256sum-compatible lists**, both writing and checking (`/c`).
- **Duplicate finder** (`/d`): it groups files by size, then compares only the first and last 64 KB of the candidates, and hashes in full only what still matches. Biggest duplicates are shown first.
- **Duplicate killer** (`/x`): it keeps the first copy in the order you give the folders. xxHash64 matches are **checked byte by byte** before anything is deleted, so a hash collision can never cost you a file. It lists each file it deletes; `/q` keeps it quiet.
- Never hashes its own output file.
- **55 KB.**

```
rcsum [/c list] [/d] [/e] [/mt:n] [/q] [/s] [/w] [/x] source [source ...]
```

---

## RCcopy

**Multithreaded file copier and mover.**

- **Auto-tuned threads** (`/mt:n`, 1–64).
- Copies **only what changed** by default; `/f` forces a full overwrite.
- **Subfolders** with `/e`, or `/e-` to skip empty folders.
- **Moves** with `/m`, which renames instantly when the move stays on the same drive. Moving a whole folder to a new name on the same drive renames the folder itself in one step, like `move`, even while files inside are in use. Moves are quiet by default.
- **Background** with `/b`: it returns at once and copies or moves behind the scenes.
- **Keep both** with `/k`, which saves a second copy as `name (2).ext`.
- **Never overwrite** with `/n`: files already in the destination are left alone.
- **Mirror** with `/w`, which clears what the copy covers first.
- **Join** several sources into one file with `/j`.
- **Exclusions** with wildcards (`/x:name`, repeatable), or a path from the top of the source (`/x:\Downloads`). Excluded items are protected from `/w` too.
- **Quiet modes** with letters picking what to show: `/q`, `/qe`, `/qp`, `/qs` …
- **SMB compression** on network copies, automatic for files that compress; video, audio, images and archives are sent as they are.
- **Protected files move too:** a source file refused with "access denied" is deleted using the admin backup and restore rights.
- **Any size:** paths up to Windows' 32,767-character limit, folder trees as deep as Windows allows, and any number of files and folders.
- The destination folder is created if it's missing.

```
rccopy [switches] source [source ...] destination
```

---

## RCdel

**Multithreaded file and folder deleter.**

- **Wildcards**, also in folder names, and whole folders with everything in them, in one call. It replaces `del` and `rd /s /q`.
- **Auto-tuned threads** on SSDs and network drives, and one thread on hard drives.
- **Read-only, hidden and system items go too.** Junctions and symlinked folders are removed without touching what they point to.
- **Background** with `/b`: the folder is renamed away and deleted behind the scenes while you carry on.
- **Keep** files or folders with `/x:name` (wildcards, repeatable), or a path from the top of the folder (`/x:\cache`); the folders above a kept item stay too.
- **Search subfolders** with `/s`, like `del /s`: `rcdel /s "cover art" *.accurip`.
- **Empty folders only** with `/e`: removes the empty folders inside, deepest first, and never touches a file.
- **Empty the Recycle Bin** on every local drive with `/bin`, and the temp folders with `/temp`; files in use there are skipped quietly.
- **Protected files go too:** files refused with "access denied" are deleted using the admin backup and restore rights.
- **Any size:** paths up to Windows' 32,767-character limit, folder trees as deep as Windows allows, and millions of files.
- **Lists what it deleted** with `/v`. A path that doesn't exist is reported, with errorlevel 5.
- **Recycle Bin** with `/r`; a permanent delete stays the default.
- **Refuses drive roots,** so a slip can't wipe a whole drive.

```
rcdel [switches] path [path ...]
rcdel [switches] /bin /temp
```

---

## RClnk

**Shortcut (.lnk) maker.**

- Sets the target, arguments, start folder, icon and comment in one line.
- **Asks for each part** when run with just a target, or with nothing, showing the defaults so Enter keeps them.
- Opens the program minimized (`/min`) or maximized (`/max`).
- Chooses where the shortcut goes with `/o`: a `.lnk` file, or a folder (the shortcut is then named from the comment, or from the target).
- The comment also names the shortcut. Start in defaults to the target's folder, and `-` leaves it blank.
- Arguments are kept exactly as typed, quotes included.
- Paths are turned into full paths, so `rclnk app.exe` works from the program's folder.

```
rclnk [/min | /max] [/o file.lnk | folder] target [args...]
      [startdir icon comment]
```

---

## RCflac

**FLAC encoder and re-encoder with its own FLAC codec written in assembly.**

- **No flac.exe and no libFLAC.** The encoder and decoder are written from scratch in NASM.
- **Maximum compression** by default: the equivalent of `-8 -e -p`, with a full search.
- **WAV → FLAC,** with the WAV deleted after a successful conversion; `/k` keeps it.
- **FLAC → WAV** with `/x`, or `/x-` to delete the FLAC once the WAV is written.
- **Quiet modes** that work the same as RCcopy's (`/q` plus letters).
- **Clear results:** names turn bright green when done, dark green when already up to date, and red when bad.

---

## RCseek

**A fast Soulseek client.**

- Written in **C with the native Win32 GUI**: no frameworks and no web views.
- Search and download, sharing and uploads, browsing a user's files, and chat and rooms.
- Shows how long each transfer took, right-click user info, and columns that size themselves.
- Your own user info, with a description and a picture, set in Settings.
- A stats window on the Log page.

---

## License

Copyright (c) 2026 Rich Champagne. All rights reserved.

**Free to share:** copy the tools and pass them around as much as you like, as long as they stay unmodified and free.

The source code isn't public yet.
