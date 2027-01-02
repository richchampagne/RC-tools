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
| [**RCsixel**](#rcsixel) | Shows a PNG as a small picture in the terminal | C, native Win32 |
| [**RCseek**](#rcseek) | Soulseek client | C, native Win32 |
| [**RCnsp**](#rcnsp) | Switch game cleaner, fixer, renamer and compressor | Python, one exe |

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

RCmux rewrites video files without touching a single frame. It cleans them up, drops the tracks you don't want, adds subtitle files, and converts MP4 and Blu-ray/TV transport streams to MKV. It does all of this with its own Matroska writer, **rcebml ('First Night')**, written from scratch in assembly.

- **134 KB**, about 18,000 lines of hand-written x64 assembly.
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
- **Tracks fixed on their own:** a remux keeps the best track of each kind and drops the rest, with no questions asked. Only when it can't tell, for example two tracks just as good or no English audio, does it show the file and wait for you: `a2 s3`, ranges like `s2-9` (same as `s2-s9`) or `s7-` (s7 to the last), `e` for everything not English, `-` for the marked ones, `left` / `right` / `down` / `up` to turn the video, `r` to keep all. `/a` keeps every track, and `/p` asks after the info view.
- **One of each, the best one:** the info view marks every track that isn't the best of its kind with a `-` after its number (`a2-`) and shows it in dark gray. Commentary and audio description tracks lose to the main track. Audio is ranked by codec (TrueHD with Atmos, DTS:X, plain TrueHD, DTS-HD MA, lossless, DTS-HD HRA, E-AC-3 with Atmos, plain E-AC-3, DTS, AC-3, Opus, AAC) and then channels. For subtitles, SRT with SDH beats SDH in any other format, which beats plain SRT, then PGS; forced-only tracks win only when there's nothing else. English or `und` always comes first.
- **SDH is spotted** from the hearing-impaired flag or "SDH", "CC" or "hearing" in the track name, for picking the best subtitle. Like every other flag except default, it isn't written to the output.
- **A guard against dropping the last video, audio or English subtitle track** by accident. Subtitles that are all in other languages can all go, and a file with no subtitles may lose all its video or all its audio, to make an audio-only or a silent file.
- **Lossless rotation** with `/r:left`, `/r:right`, `/r:down` (180°) or `/r:up` (none). Not a single frame is re-encoded: RCmux sets Matroska's rotation flag, which players such as MPC-BE, mpv and anything built on FFmpeg follow. It turns from how the video plays now, and the info view shows `rotated left`, `rotated right` or `upside down`. Phone videos keep their rotation when MP4 becomes MKV.
- **Keys while it remuxes:** `i` prints the file's info and tracks right above the bar, and does the same for every file in the batch until you press `i` again. `d` pauses the remux and asks which tracks to drop: pick some and that file starts over without them, or press Enter and it carries on where it was. `p` pauses at once, mid-file (`p` again carries on), `s` pauses and shows the summary. `q` stops after the current file, `q` again or Ctrl+C stops now, `c` cancels the stop. The messages show on their own line under the bar and are erased afterwards.
- **Default cleanup:**
  - strips track names, tags, chapters and attachments
  - titles the file by its name, less a `.dovi` or `.av1` marker (`movie.dovi.mkv` is titled `movie`)
  - writes BCP 47 languages (`en`, `fr`, `de`)
  - converts ASS, SSA and WebVTT subtitles to SRT
  - orders tracks video, audio, subtitles, with the first of each as default
  - builds a fresh seek index
  - keeps codec data, HDR and Dolby Vision intact

  `/k` leaves everything as it is.
- **Leaner files:** drops H.264/HEVC delimiters, filler and repeated parameter sets (picture, HDR and Dolby Vision untouched) and joins PCM audio blocks. `/k` leaves them as they are.
- **Built for the disk:** reads run ahead of the parser, unbuffered. When source and destination share one hard drive, it reads and writes in big alternating turns (up to 1 GB, by free RAM). AVX2 handles the big copies.
- **In-place remux with `/o`:** the original is replaced only after a successful write.
- **Unfinished files show it:** output is written as `name.mkv.rctmp` and gets its real name once done.
- **Updates itself** with `/u` from this repo.
- **Up-to-date check:** files already written by the current rcebml, still clean (no chapters, attachments, tags, track names or flags other than default) and titled by their file name are skipped. `/f` forces a remux anyway.
- **Subtitle files beside the source go in:** `name.srt`, `.ass`, `.ssa`, `.vtt`, `.sup`, and tagged ones like `name.en.forced.srt` or `name.English.sdh.srt`. They're deleted once the remux succeeds.
- **MP4, MOV and M2TS become MKV** next to the original, and the original is removed once the remux succeeds. `/m` (Matroska only) makes wildcards skip them.
- **Batches** with wildcards and several masks, a summary with totals and speed.

```
rcmux [/a] [/d list] [/f] [/k] [/m] [/o] [/p] [/r:dir]
      [/t title] [/u] [/w] source [...] [destination]
```

---

## RCsum

**Fast file hashing: checksums, checking and duplicate finding.**

- **xxHash64** by default for raw speed, or **SHA-256** with `/s`.
- **Multithreaded** with automatic tuning: up to 64 threads on SSDs and network drives, and one thread on hard drives so they don't thrash.
- **sha256sum-compatible lists**, both writing and checking (`/c`).
- **Duplicate finder** (`/d`): it groups files by size, then compares only the first and last 64 KB of the candidates, and hashes in full only what still matches. Biggest duplicates are shown first. Folders are scanned by several threads at once on SSDs.
- **Duplicate killer** (`/x`): **deletes as it scans**, so the copies in the folder you're in are gone before it reaches the subfolders. The first copy found is kept: your folder before its subfolders, earlier sources before later ones. Same-size files are compared by their first and last 64 KB, then **byte by byte** before anything is deleted, so nothing is ever deleted on a hash match alone. A live line shows files scanned, deleted and space freed, with the file at hand under it; deleted files are listed above it. `q` stops at once and keeps what's done.
- **Keys while it runs:** `p` pauses and continues, `s` keeps the window open at the end (the live line shows "stays open"; `s` again cancels), `q` stops.
- **Empty files are never touched** unless you add `/0`, which counts them as duplicates of each other.
- **A summary at the end,** stopped or not: `2068 files  8.9 GiB  485 deleted  2.3 GiB freed  in 0:42.710`.
- **Quiet modes** that work the same as RCcopy's (`/q` plus letters).
- Never hashes its own output file.
- **Updates itself** with `/u`: rcsum.exe from GitHub, if newer.
- **60 KB.**

```
rcsum [/x] [/d] [/e] [/c list] [/0] [/s] [/q[efps]] [/mt:n] [/u] [/w]
      source [source ...]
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
- **Smaller than `flac -8ep`** on every test file: more windows, every predictor order and precision tried, variable block sizes, and the final choice costed to the exact bit.
- **Every frame verified:** each new frame is decoded again and compared sample by sample with the source before the file is replaced. If anything differs, the original is left untouched.
- **Fast:** all logical processors, a 16-bit path that does 16 multiply-adds per instruction, AVX-VNNI on CPUs that have it, and decoding overlapped with encoding.
- **WAV → FLAC,** with the WAV deleted after a successful conversion; `/k` keeps it.
- **Strips all metadata** by default; `/m` keeps tags, pictures and cue sheets.
- **`/c` compatible mode** for older hardware players: fixed 4096-sample blocks and only the most widely supported coding options.
- **FLAC → WAV** with `/x`, or `/x-` to delete the FLAC once the WAV is written.
- **Quiet modes** that work the same as RCcopy's (`/q` plus letters).
- **Clear results:** names turn bright green when done, dark green when already up to date, and red when bad.

```
rcflac 261228.1341
```

| Switch | Meaning |
|---|---|
| `/e` | include subfolders |
| `/x` | extract `name.flac` to `name.wav`, keeping the FLAC; `/x-` deletes the FLAC |
| `/k` | keep the WAV after converting it |
| `/m` | keep metadata: tags, pictures, cue sheets and application blocks |
| `/f` | update: re-encode every file not made by this exact version; overwrite an existing `.flac` (from WAV) or `.wav` (with `/x`) |
| `/ff` | force: re-encode every file, even this version |
| `/t` | test only: decode, CRC and MD5 check, nothing written |
| `/q` | quiet; letters show parts: `e` errors, `f` files, `p` progress, `s` summary (`/qes`) |
| `/c` | compatible: fixed 4096-sample blocks, no escape codes, 4-bit rice parameters for 16-bit audio |
| `/mt:n` | threads 1–64 (default: all logical processors) |
| `/b` | drop an undecodable last frame (old FFmpeg bug) instead of failing |
| `/h` | no title line |
| `/r:bits,rate,channels,vendor` | require a format; others go to `.RCflac.BAD\BITS`, `KHZ`, `CHANNELS` or `VENDOR` |
| `/i` | info for scripts: `ok\|bits\|rate\|channels\|vendor\|name` per file; `/ti` tests first, failures print `bad\|...` and stay put |
| `/w` | no color |
| `/u` | update `rcflac.exe` to the latest version on GitHub |

`source` is any mix of files, folders and masks (`*.flac`, `*.wav`, `m*`). A folder means every `.flac` and `.wav` in it. Bad folders of any RC tool (`.RC*.BAD`, e.g. `.RCflac.BAD`, `.RCseek.BAD`) are always skipped.

Errorlevels: `0` ok, `1` bad or failed files, `2` bad switch, no source or CPU too old, `3` stopped, `5` nothing found.

**What it does to each file**
- **FLAC is re-encoded in place:** written to `name.flac.rctmp` and swapped over the original only when every frame has round-tripped. Attributes such as read-only are kept.
- **Junk in front or behind is dropped:** ID3v2 tags in front (even several), anything else before the `fLaC` marker (searched up to 16 MB), and ID3v1/APE tags at the end.
- **The source is checked fully:** every frame's CRC-8 and CRC-16, the sample range, the total length and the MD5.
- **WAV input:** 8, 16, 24 and 32-bit integer PCM, 1 to 8 channels, plain and extensible. Extra chunks are skipped, and a data size that runs past the end of the file (an unfinished recording) is cut to what's there. Float WAVs are reported and left alone. An existing `name.flac` is skipped unless `/f`.
- **WAV output (`/x`):** byte-identical to `flac -d` in testing. Plain PCM header for 1–2 channels at 8 or 16 bits, extensible with the speaker layout for anything else. An existing `name.wav` is skipped unless `/f`.
- **Bad files** (broken source: not FLAC, bad header, CRC error, lost sync, truncated, MD5 mismatch) are moved to a `.RCflac.BAD` folder beside them.
- **Failed files** (can't open, read or write error, out of memory, unsupported format, verify failure, can't replace) are left exactly as they were.
- **Symlinks:** a FLAC that's a symlink has the real file it points to re-encoded, and the link stays a link.

**What it writes**

Only `fLaC`, STREAMINFO (block size range, frame size range, rate, channels, bits, total samples, MD5), a SEEKTABLE with a point every 10 seconds, and a VORBIS_COMMENT holding just the vendor string `RCflac <version>`, the program version that wrote the file (shown by MediaInfo as the writing library). No padding, tags, pictures, cue sheets, ID3 or APE.

With `/m`, the original tags go into that VORBIS_COMMENT after the vendor string, and pictures, cue sheets and application blocks follow it unchanged, in their original order. Padding and the old seek table are still dropped.

**Up-to-date check and versions**
- **Two version stamps:** the program version, which is written into each file and shown in the title, help and exe properties, and the engine version (`261218.1211`), which changes only when the encoder's output changes.
- **Files already done are skipped:** a file counts as done when its vendor stamp is the engine version or newer, its block mode matches (variable by default, fixed with `/c`), and, without `/m`, it has no tags and its blocks are exactly the three above. A program update that doesn't change the encoder never re-encodes the library.
- **Skipping is instant:** only the first 64 KB is read, so a done file costs about a millisecond however big it is.

**The encoder**
- **Variable block size:** each 4096-sample section is encoded as one frame and as two halves, each half again as one frame or two quarters, down to 1024 samples. The combination with the fewest bytes is written. On real music this is 0.28% smaller than fixed blocks (0.01% to 0.55% per song) at about 2.9x the encoding time. `/c` uses fixed 4096-sample frames.
- **Compatible mode (`/c`):** fixed blocks, no escape-coded partitions, and 4-bit rice parameters for 16-bit audio, the spec's (RFC 9639) recommendation for the widest decoder support.
- **Stereo:** left, right, side and mid are all encoded in full, and the cheapest of L/R, L/S, S/R and M/S is written. 32-bit stereo is coded independently.
- **Subframes:** CONSTANT when every sample is the same, wasted low bits shifted out, VERBATIM as a fallback so a frame never costs more than raw PCM, and FIXED predictors of order 0 to 4.
- **LPC, orders 1 to 12, 9 windows:** tukey(0.5), partial_tukey(2), partial_tukey(3) and punchout_tukey(3), the same window set as flac 1.5's `-8` (`subdivide_tukey(3)`).
- **The search:**
  - autocorrelation in double precision and Levinson–Durbin for every order
  - every window and order ranked at precision 15
  - the best 8 tried at every precision from 5 to 15, quantized with error feedback
  - the best 4 candidates overall costed to the exact bit
- **Residual coding:** exact costing over partition orders 0 to 8 (up to 256 partitions), both rice methods (5-bit parameters when k > 14), and escape partitions with raw values when cheaper, including 0-bit ones for stretches of silence.
- **Overflow-safe:** a predictor whose prediction or residual won't fit in 32 bits is ruled out instead of producing a bad file.

Roughly flac 1.5's `-8 -e -p -r 8` plus variable block sizes and exact final costing.

| Test file (bytes) | flac -8 | flac -8ep | RCflac |
|---|---|---|---|
| 16/44.1 stereo | 3,354,305 | 3,352,103 | 3,351,293 |
| 24/96 mono | 1,782,469 | 1,781,330 | 1,780,981 |
| 16/48 6-channel | 1,444,115 | 1,443,164 | 1,442,900 |
| 24/48 stereo with silence | 1,812,577 | 1,811,141 | 1,809,419 |
| 8-bit stereo | 53,656 | 52,841 | 52,809 |
| 16-bit, mostly silence | 896 | 896 | 485 |

`flac` is 1.4.3 with its metadata stripped. Every RCflac file decodes bit-exact with the reference decoder.

**Speed**
- **Threads:** one per logical processor (24 on a Core Ultra 9 285). Frames are handed out from a shared counter, so P-cores and E-cores balance themselves.
- **Chunks:** audio goes through in chunks of threads × 8 frames, in two alternating buffers. While the threads encode one chunk, the main thread checks its MD5 and decodes the next into the other buffer.
- **16-bit path:** when a signal fits in 16 bits (most music), the predictor loop uses `vpmaddwd` on sample pairs, with the coefficients kept in registers, a separate unrolled loop for each predictor size, and 32 samples per pass. 24-bit audio uses the general AVX2 path.
- **AVX-VNNI:** on CPUs that have it (Intel Alder Lake and newer, including Arrow Lake), the multiply and add become one instruction (`vpdpwssd`). It's picked at startup, and both paths give identical output.
- **Where the time goes** (one thread, 16-bit stereo): trying predictors 36%, rice cost estimates 26%, exact final costing 19%, autocorrelation 10%, everything else 9%.
- **Not used:** ranking predictors by the Levinson error estimate instead of computing each one would be up to 1.8x faster, but it makes files 0.05% bigger.

**Console**
- Lines never go past 79 characters: long folder and file names are shortened in the middle with `…`, so the start and the `(2).flac` end stay visible.
- Title in bright white with the version in gray.
- File names too long for the line lose `.flac` first, then are shortened in the middle.
- Up-to-date files show their name in dark green, with `up to date` in white at the right edge.
- Keys while it runs: `p` pauses (p again continues), `s` keeps the window open at the end to read the summary, `q` or `Ctrl+C` stops.
- The 20-cell cyan progress bar, then sizes in and out, the change and the time for each file.
- When output is redirected to a file, there are no colors, and skipped files get a text line instead.

**Requirements**
- 64-bit Windows.
- A CPU with AVX2, FMA, BMI1/2 and LZCNT: Intel Haswell (2013) or AMD Zen (2017) and newer. On anything older it says so and exits with errorlevel 2 instead of crashing.
- AVX-VNNI is used when present.
- **86 KB.**

**Building:** NASM 2.16 and mingw-w64 `ld` and `windres`. The sources are `rcflac.asm` (front end, files, WAV, pipeline, threads, output), `enc.inc` (encoder and per-frame verify), `dec.inc` (decoder), `md5.inc`, `rcflac.rc` and `rcflac.ico`. The AVX-VNNI instruction is emitted as raw bytes by the `VDPW` macro, because NASM 2.16 can't encode it.

---

## RCsixel

**Shows a PNG as a small picture right in the terminal.**

- **Sixel graphics:** works in Windows Terminal 1.22 and newer (Preview and Canary), and other Sixel terminals.
- **Reads any PNG:** 1 to 16 bits, gray, palette, color and alpha, interlaced too, with its own decoder.
- **Fits the window:** scaled down to 400 pixels on the longest side (`/s:n` for another size), never enlarged.
- **256 colors with dithering,** so photos stay smooth.
- Big scans show in about a second.

```
rcsixel [/s:n] [/w] file.png
```

---

## RCseek

**A fast Soulseek client.**

> **Keep the `data` folder with rcseek.exe.** RCseek makes a `data` folder and **RCseek.db** next to rcseek.exe the first time it runs, and keeps everything in them: your login and settings, searches, Search list, transfers, buddies, blocked users, Notes, chat and stats. Nothing goes in AppData, and the only registry entry is the **Start with Windows** one, which follows rcseek.exe when you move it. If you move rcseek.exe, move the `data` folder and RCseek.db with it, or it starts fresh. To back up or copy RCseek to another PC, copy all three.

- Written in **C with the native Win32 GUI**: no frameworks and no web views.
- Search and download, sharing and uploads, browsing a user's files, and chat and rooms.
- **Search list:** paste a list of songs (Artist - Title), or drop or paste music files, folders and .m3u lists, and it searches for FLAC copies of each one in the background, shows every copy found, and downloads the ones you pick (double-click a song for every copy). Song lists dropped in RCseek's folder are picked up on their own. Songs nothing was found for are searched again about once a day.
- **Filters** for words, file types, 16-bit / 24-bit, video, free slots, and names to hide, with a history of filters you've used.
- **Upload control:** a minimum upload speed (slow ones are stopped and told why), and an optional **human check**.
  - **The question:** someone new names the missing letter in a row of 6 by PM (like `e f g _ i j`). Answering once lets them in for good. Buddies and people in your Notes are never asked.
  - **Daily free share:** until they answer, a person still gets up to **50 files and 5 GB a day** (Settings, beside Human check), with no question. Anything past that waits for their answer, or for the next day's share, which releases it on its own. Set files to 0 to make everyone new answer first.
  - **Reminders:** no answer in a day sends the question again, up to **3** times (Settings); the last one says "Final reminder". Asking for a file starts the day over.
  - **No time limit:** what they asked for waits, even across restarts.
  - **By hand:** right-click their chat: **Pass human check** lets through only what they have waiting now (it doesn't let them in for good: later requests still need the answer or fit in the daily share); **Ask human check again** resends it, saying which time it is. Right-click the **Human check only** title to remove everyone past the final reminder.
- **Transfers** with find (Ctrl+F), retry failed, sortable columns, and how long each one took.
- **Notes:** albums and people you want to come back to, with your own notes, on their own tab.
- **Live** tab: who is online and what they are doing right now.
- **Notify when online** for the people you pick, and **automatic backups** every few hours or days.
- Buddies, blocked users, your own user info with a description and a picture, and an all-time stats window.
- Tooltips on everything, and they can be turned off in Settings.
- **Updates itself:** it checks the releases here every half hour, downloads a newer RCseek, and switches to it the next time it starts (or right away from **Update to ... and restart** on the window's icon menu). It can be turned off in Settings.

## RCnsp

**Cleans, fixes, renames and compresses Switch games in one pass.**

```
rcnsp [--keys file] [--db file] [--nocompress] [--verbose] [file|mask ...]
```

With no file or mask it does every `.nsp` `.nsz` `.xci` `.xcz` `.nup` in the current folder. Folders and other file types are never touched. Each file goes through:

- **cnmt:** adds a missing cnmt.xml or fixes a broken one, rebuilt from the encrypted cnmt.nca so it always matches the real contents.
- **nsp:** checks every NCA's size and SHA-256 against cnmt.xml, drops junk (deltas, leftovers) and puts the parts in the standard order. The file is rewritten only when something changes.
- **name:** renames to `Title [TitleID] [vVersion]` with the official name from titledb. Updates and DLC are named after their game.
- **nsz:** `.nsp` to `.nsz` and `.xci` to `.xcz`, with block compression on all cores. The result is verified, and the original is deleted only after a good verify.

Bad files go to `.BAD`, duplicates to `.DUPE`, and a summary shows the total space saved. `q` or `Ctrl+C` stops cleanly (the half-written file is deleted, errorlevel 3).

| Option | What it does |
|---|---|
| `--keys` | keys file (default: prod.keys or keys.txt in the current folder, next to rcnsp, or in `%USERPROFILE%\.switch`) |
| `--db` | titledb (default: US.en.json next to rcnsp, downloaded once and refreshed weekly) |
| `--nocompress` | check, fix and rename only |
| `--verbose` | also show the cnmt result when it's already fine |

Examples: `rcnsp` does everything in the folder, `rcnsp z*` only names starting with z, `rcnsp --nocompress` fixes and renames but keeps .nsp/.xci.

---

## License

Copyright (c) 2026 Rich Champagne. All rights reserved.

**Free to share:** copy the tools and pass them around as much as you like, as long as they stay unmodified and free.

The source code isn't public yet.

**Found a bug or have a great idea?** Post it on the [Issues](https://github.com/richchampagne/RC-tools/issues) page.

What changed in each build is in the [changelog](CHANGELOG.md).
