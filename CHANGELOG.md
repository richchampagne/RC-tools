# Changelog

What changed in the RC tools, newest first. Versions are the build's date and time, `yymmdd.hhmm`.

Older entries are the highlights, gathered from the build notes, so not every build has its own line. From now on every build gets one.

- [RCseek](#rcseek)
- [RCmux](#rcmux)
- [RCsum](#rcsum)
- [RCflac](#rcflac)
- [RCsixel](#rcsixel)
- [RCcopy](#rccopy)
- [RCdel](#rcdel)
- [RClnk](#rclnk)
- [RCnsp](#rcnsp)

---

## RCseek

### 270101.1918
- Send now on many files no longer locks up the window: they go 20 at a time.
- Files waiting their turn after Send now show "Sending next".

### 270101.1908
- Send a file...: right-click a person. They are asked first, and the files go after they reply yes.
- Ask and send: right-click aborted or failed uploads in Transfers to ask, then offer them again.
- Files are accepted from a person after you reply yes to their question, until RCseek closes.
- Send them the list: message a person the files that were not sent.
- F3 and Shift+F3 find the next and previous match in every Ctrl+F box.

### 270101.1827
- Right-click a person: Allow without sharing (the human check and speed limit still apply)

### 270101.1815
- Settings are kept in RCseek.db (rcseek.ini is moved in), and so is the "running" flag (rcseek.run)
- rcseek.hang is written to %TEMP%
- Search history no longer falls back to a file when the database is busy
- The title bar shows the name and version again; speeds show there while the mouse is on the taskbar or when minimized

### 270101.1539
- Log: keeps your place while you read; Ctrl+F find; Pause; Days to keep
- Hovering the taskbar button shows up/down speed (title bar no longer shows text)
- Searches tab under stats shows searches again
- "Tried to reach you" is only logged when nobody has connected in since login
- Transfer status says "Transfer"

### 270101.1524
- The log, transfers, buddies and other lists, saved searches and saved browse lists are now kept in RCseek.db (the old files are moved in)
- Live tab shows downloading and finished files; Online/Away/Offline follows the server
- Browse and Search list show when Search filters are on; click to switch them off there
- Only a private message about something else blinks the Chat tab; a human check answer does not
- "Share at least" chats are grouped with the human check; human check notes are no longer logged
- Speed shows when hovering the taskbar button, not on the open window

### 270101.1500
- Chat tab no longer blinks for the human check or their answers
- A new message moves the chat to the top, in blue until read; buddies keep the buddy color
- Up/down speed on hovering the taskbar or tray icon (also in the title bar)
- A closed Test port result shows what to check when you hover it

### 270101.1452
- Live tab: Find (Ctrl+F), Pause, and why someone is still queued; When sorts newest first
- Log shows newest first by default
- Ask quiz in the Transfers right-click menu; quiz messages go out 20 to 30 seconds apart
- Passing the quiz removes a chat that was only the quiz
- A stalled or slow upload gets the slot back after 15 seconds when nobody else wants it; status says Stalled or Slow

### 270101.1419
- Human check question is delivered again (the server drops messages with line breaks); ones that never arrived are sent again
- Transfer status is one short word; hover for the reason and retry time
- Auto rescan: pick off, 1, 3, 6, 9, 12 hours or daily
- Chat lines that stayed blank until highlighted are redrawn
- Right-click menus on a person in Transfers act on what you clicked; the menu no longer cuts off its bottom items
- Add to buddies sends what they have waiting or failed right away; buddies are never judged for speed
- The Chat tab blinks until the message is read

### 270101.1342
- Live tab: who is online and what they are doing (downloading, waiting, browsing you, searches you matched, messages)
- Buddies are watched for online status
- Test port button in Settings, next to the listening port
- Log: says when someone tried to reach you and couldn't

### 270101.1316
- First run: the window is sized to your screen and scaling (maximized if it won't fit)
- Settings: in a narrow window the credits move below the page instead of being cut off

### 270101.1209
- Notify when online: right-click a user for a tray note and a line in Chat when they come online
- Search tab: Clear finished on the right-click menu
- Backups every 3, 6, 9 or 12 hours, or days
- Transfer history and stats are kept in RCseek.db (the old files are copied in on first start, then removed)
- Transfers status shows "Closed" (hover for the full reason)
- A rcseek.exe_ that isn't newer is removed at the update check
- Minimize / X button: tray and taskbar in yellow

### 270101.0213
- Notes, Search list, chat history, download history, search and filter history are kept in RCseek.db (the old files are copied in on first start, then removed)
- Browse: double-click a file or folder that is still downloading to cancel it (Ctrl+Z brings it back)
- Backups: Keep box (newest N, 0 = all) and Back up now
- RCseek.db is a single file
- A waiting rcseek.exe_ is checked for every half hour, like GitHub

### 261231.1215
- Settings: Browse for the backup and download folders opens where you've typed (b: is the root of b:, a folder that isn't there yet opens at the nearest one that is)

### 261231.1209
- Settings: Backup folder and Back up every N days (0 = off): a new "RCseek backup yymmdd.hhmm" folder with your settings, lists, history, stats and RCseek.db
- RCseek.db beside rcseek.exe, ready to hold things a little at a time (nothing moved into it yet)
- Distributed network: takes the lowest-level parent when several are offered
- Log: "shares N files: turned away" once per person per 10 minutes; they also get the reason as a PM, once a day

### 261231.1141
- Transfers: a gap under the Slots / Pause sharing / Find row so the list header doesn't touch it
- The log now says how RCseek ended (window closed, quit or update, Windows ending the session) and notes at the next start if the last run ended without a normal exit
- The update check only looks at RCseek's own releases, so other tools' releases can't push it out of sight

### 261229.2128
- Transfers: a gap under the Slots / Pause sharing / Find row so the list header doesn't touch it

### 261228.1431
- Stats: new Searches tab (every search with who asked, found or not); Lately shows up/down arrows; scrolling no longer jumps back and the view holds still while you're scrolled down
- Command-line switches: /u (update now), /q (quit), /min, /tray
- After an update RCseek comes back as it was: tray, minimized or normal window
- Resumed downloads go back up to 16 MB before continuing

### 261227.2341
- Uploads: Pause sharing / Resume sharing button (no new uploads start, searches aren't answered; running ones finish)
- Transfers status shows Sharing for a person turned away for sharing too little; hover has the full reason
- Slots box lines up with its label
- Notes tab sits after Chat

### 261227.1256
- Leftover .tmp files from a crash during a save are deleted at start

### 261227.1251
- Every data file is now written whole beside itself and swapped in (lists, history, Search list, stats, hidden answers, Notes), so a crash or power loss can't leave a half file

### 261227.0740
- Human check: the missing item is now randomly a letter (a to z) or a digit (1 to 9), for people who can't read English

### 261226.1358
- Search list, copies pane: Clear finished takes the finished copies off the pane and their downloads out of Transfers; Transfers' Clear finished clears them from the pane too

### 261226.1213
- Search list: Clear finished in the copies pane; clearing finished here also clears Transfers, and Transfers' Clear finished clears the got songs here
- Search list: taking a song's download out of Transfers removes the song (Ctrl+Z brings it back); no more Removed from Transfers status

### 261226.1201
- Search list, copies pane: no Exempt user there; Remove song added under the user items

### 261226.1137
- Search list: a person's row shows the total size and length of all their copies, not just the first

### 261226.1124
- Uploads give way to other programs: when torrents, Plex or anything else uses your upload line, uploads slow down, then speed up when it is free (Settings: Give way to other programs)
- Copy name (Ctrl+C) in the Search list; Copy name added to Transfers and Browse

### 261225.2357
- Downloads list: saved safely (never half-written), backed up, and restored if it ever comes up empty
- Search list: right-click a Status that says "hidden by filters" for Show hidden / Hide filtered again
- Search list: Clear finished also on the empty-area menu; the tab shows how many are on the list
- Drop a list or music anywhere in RCseek: straight to the Search list; lines with nothing to search (___ - ___) are skipped
- Slow uploaders keep their slot until someone is waiting, then the slowest goes back in line (no more stopping for speed)

### 261224.1323
- Slots box on Transfers: flat, no border

### 261224.0910
- Upload slots arrows: small, dim, no bright white

### 261224.0826
- Retry, Send now and Add user to Notes no longer exempt anyone: a quiz answer is still needed next time
- New right-click Exempt user / Remove exemption: never asked the human check, never stopped for speed

### 261223.2210

- Chat: old chats are cleaned when opened (blank lines and stray control characters)

### 261223.1646

- Chat: blank lines in a message no longer leave a big empty gap; the log has a left margin

### 261223.1642

- User info is a card over the window, not a tab (Esc closes; Stats comes back)
- Transfers: status says just Timeout / Offline / Connect; the full reason is in the hover
- Letters typed in any list jump to the first name starting with them (quick letters add up)
- Ctrl+Y works again in chat
- Chat log repaints fully
- Hover on a name no longer starts with spaces

### 261220.1350

- Ctrl+Y / Ctrl+Shift+Z redo for everything Ctrl+Z undoes
- Search list: User info, Message, Buddies, Block on copies; Clear finished; Status sorts by what it says
- Stats: right-click a person or file
- User info: Human check line (and the name no longer goes blank)

### 261220.1221
- Transfers status shows just the reason (Timeout, Cancelled, Speed...), no Failed
- Send now works on any upload line, failed ones too; Retry is for downloads
- Chat list: ? marks a human check not answered yet, arrows show who wrote (up you, down them)
- Stats: human check accepted / not accepted
- Name and credits in Settings can be selected and copied

### 261220.1210
- Stats updates live while it is open

### 261220.0137
- Send now is kept after a restart

### 261220.0118
- Start screen says Updating... on the first start after an update

### 261220.0106
- Hover tips always stay fully on screen

### 261219.2353
- Start: a logo with "Loading..." shows while the saved lists load, then the window opens (it no longer looks locked up)

---

## RCmux

### 270101.1819
- + subtitle lines line up with the name after ->

### 270101.0100
- MP4/MOV: track names and default flags are read, so SDH subtitles are picked

### 270101.0048
- Pause line shows n skip

### 270101.0039
- n skips the movie being remuxed (partial output deleted) and goes on to the next.

### 261229.2145
- Info view: duration shown as 2h 38m (38m under an hour)

### 261229.1922
- /u: updated is bright green, up to date is dark green, like the other tools

### 261229.1917
- File name while working is dark yellow

### 261229.1835
- /p: new drop tracks prompt, three lines with colored keys

### 261229.1831
- /p: blank line between the info view and the drop tracks prompt

### 261229.1825
- Info view: yellow 4K after the resolution when the video is 3840 wide or more

### 261229.1408
- A file that ends up with 3 tracks or fewer gets und written as en on every track

### 261229.1407
- Info view: labels right-aligned again, Library lined up with Application

### 261229.1403
- Info view: labels flush left, values lined up at column 14

### 261229.1356
- /h: also no folder or file name and no blank lines above the info view (a script's header shows them)

### 261229.1350
- /h: no blank line above the first file; info view leaves no blank line after the last file; Library label flush left

### 261229.1344
- /h: no program line above the info view (was a help alias; /? still shows help)

### 261229.1336
- Info view: Application and Library on separate lines again

### 261229.1323
- Info view: title dark yellow, an older version in Written is dark red

### 261229.1317
- File name while working is yellow again

### 261229.1309
- Info view: new layout, gray labels, Size and Duration on one line, Written on one line, blue codecs and container, dark yellow track labels

### 261229.1255
- /u: "up to date" is bright white like "updated"

### 261229.1251
- Info view: file name and track labels (v1, a1, s1) are yellow again (non-English labels still red)

### 261229.1248
- /u: "updated" is bright white

### 261229.1246
- Up to date lines: file name dark green, status word bright white
- Info view text values (title, container, codec, language) are yellow again

### 261229.1243
- Info view duration is hours:minutes, no seconds or milliseconds

### 261229.1241
- "up to date" is dark green, as in the palette

### 261228.1345
- /u: no blank line above the update line

### 261228.1337
- /u colors match the palette (name cyan, version gray, up to date dark green, updated bright green)
- /u no longer schedules a delete at reboot: the old exe is deleted on the next run

### 261228.1329
- Colors now match the shared RC tools palette (bar, numbers, help, title)

### 261228.1232
- Removed the ETA from the bar (it kept jumping); elapsed time still shows at the end

### 261228.1125
- Help and info header: name and version, copyright, GitHub link (no name on the title line)

### 261228.0133
- c cancels a q (stop after this file); the message says so

### 261228.0122
- s shows the summary so far and pauses (also while paused)

### 261228.0113
- The stops-after-this-file and paused messages go on their own line under the bar and are erased when the file ends

### 261228.0108
- q stops after the current file; q again (or Ctrl+C) stops now

### 261228.0107
- p pauses right away, mid-file; the bar line shows paused with p continues, q quit

### 261228.0058
- Info view: the writing application shows as RCmux and the library as rcebml, names in green; the version is dark green when it is this build or newer, red when older

### 261227.1750
- Faster up-to-date check: reads 64 KB of each header, and asks the drive type once per volume, not for every file

### 261227.1746
- The up-to-date check at the start of each file reads 1 MB of the header, not a whole 16-64 MB buffer, so a folder of finished files goes by faster

### 261227.1648
- A file stopped with `q` or Ctrl+C is no longer counted as failed in the summary

### 261227.1437
- Fixed: on one spinning drive the first bar took up to 30 s and q / Ctrl+C didn't work meanwhile. It read up to 4 GB before starting; turns are now 128 MB at most and the first one is read alone

### 261227.1415
- `p` and `q` now work between files too, so they work while it goes through up-to-date files

### 261227.1402
- /h:command removed

### 261227.1333
- Every line starts at column 1 like RCflac; names fit the real window width, not 80 (the old limit). Info view and help shifted left one

### 261224.0856
- Help: best-of-kind audio order reworded (TrueHD with Atmos / plain TrueHD, E-AC-3 with Atmos / plain E-AC-3)

### 261223.1636
- Subtitle or audio that is just as good as the one kept (same codec, language, default) is marked in magenta in the track list so you check it before it's dropped

### 261219.0042
- `/u` updates rcmux.exe to the latest version here on GitHub.
- Output is written as `name.mkv.rctmp` and renamed when done, so an unfinished file is easy to spot. A destination that already exists still needs `/o`.
- Writing application is the official name: "RCmux 261219.0042".
- The up-to-date check goes by the rcebml version only, so the name change to 'First Night' doesn't make files remux again. Older files saying "rcmux" still count.
- Fixed: preallocating the output (261218.1441 had stopped doing it).

### 261219.0031
- rcebml is now called 'First Night' (same engine, so nothing gets remuxed again).

### 261218.1441
- **New rcebml 261218.1441:** files written by older versions get remuxed once more.
- **Smaller video:** drops H.264/HEVC access unit delimiters, filler, and in-stream copies of the parameter sets the header already holds. The picture is untouched, and Dolby Vision and HDR10+ data are kept.
- **Smaller PCM:** consecutive PCM audio blocks are joined, up to 100 ms each, in timestamp order.
- **Faster reads:** four reads run ahead of the parser, unbuffered.
- **Same spinning drive:** source and destination on one HDD read and write in big turns (64 MB to 1 GB, by free RAM), never at the same time, so the head stops jumping.
- **AVX2:** large memory copies, and the start-code scan for TS/M2TS.
- `p` shows "pausing" until the file ends.

### 261218.0150
- "up to date" lines up on the right, ending at column 80 for every file.

### 261218.0144
- `i` and `d` stay on the same screen: the info and tracks print under the file's name, above the bar, with no screen switching or clearing.

### 261218.0141
- Lines never go past column 80, even in a wider window: long names are cut in the middle so "up to date" ends at column 80.

### 261218.0133
- `i` stays on until pressed again: every file in a batch shows its tracks while it remuxes.

### 261218.0103
- **Keys while remuxing:** `i` shows the info and tracks on their own screen (`i` again goes back). `d` pauses and asks which tracks to drop: picked ones start the file over, Enter carries on where it was.

### 261216.1927
- The title leaves out a `.dovi` or `.av1` marker in the file name: `movie.dovi.mkv` is titled `movie`.

### 261216.1800
- Open-ended ranges: `s7-` drops s7 to the last. `s2-9` is the same as `s2-s9`; the help says so.
- The version line no longer shows mid-batch when a file stops to ask which tracks to keep.

### 261215.1939
- The info view splits tags: `Tags: 1 file, 3 tracks`.

### 261214.0956
- A remux fixes tracks on its own (keeps the best of each kind) and only stops to ask when it can't tell. `/a` keeps all tracks. No timed pause.
- Commentary and description tracks lose to the main track.

### 261212.0648
- Long names are shortened in the middle to fit the window, keeping the start and the `.mkv`.
- A file counts as up to date only if it's clean: no junk tags, names or flags except default, exactly one default per kind, and the title is the file name.
- The drop guard refuses to drop all the subtitles only when one is English or `und`.

### Late November to early December 2026
- **Input:** MP4/MOV and M2TS, alongside Matroska. Subtitle files beside an MP4/MOV (`name.srt`, `.ass`, `.ssa`, `.vtt`, `.sup`, with language and forced/SDH in the name) go in as tracks.
- Dolby Vision and HDR10 kept, Atmos and DTS-HD detected.
- **Drop prompt** after the info view: drop tracks (`a2 s3`, ranges like `s2-s20`), `e` for every track that isn't English, `-` for marked tracks, `r` to remux, a 30-second timer. Guards stop it dropping the last video or audio.
- **Rotation** with `/r:left|right|down|up`, losslessly, by a Matroska flag.
- Switches `/o` (overwrite, or remux in place and skip files already up to date), `/f` (force), `/d` (drop), `/h:` (run a command before each file), `/k`, `/m` (Matroska only), `/t`, `/w` (all white).
- Info view grouped by video, audio and subtitles, labels lined up, help in color.
- The writing library got its own version, rcebml 261123.1122 ('First Light'), which only changes when the code that writes the file changes.
- "no files match" lists the masks it looked for.

---

## RCsum

### 270101.0123
- s again cancels keep open

### 261231.1910
- s shows "stays open" at the end of the live line (scan, bar and /x), so you can see it took
- The paused line lists s too: p continues, s keep open, q quit

### 261228.1337
- /u colors match the palette (name cyan, version gray, up to date dark green, updated bright green)
- /u no longer schedules a delete at reboot: the old exe is deleted on the next run

### 261228.1125
- Help header: name and version, copyright, GitHub link

### 261228.1040
- Colors match the shared RC tools palette (RCsum bright cyan, versions gray, switches and keys cyan, numbers green, bar cyan on gray)

### 261228.1030
- Title line RCsum <version> on top of the output; /h leaves it out

### 261228.0843
- /x: counts the files first, then the live line shows scanning n / total files

### 261228.0130
- s no longer pauses: it keeps the window open at the end (press any key) after the summary

### 261228.0129
- s shows the summary so far under the status line, then the paused line

### 261228.0118
- /x: the folder line under the scan status shows the full folder path (a . argument showed a lone dot)

### 261228.0114
- The paused message goes on its own line under the status line, not in it

### 261228.0107
- p now shows paused with p continues, q quit next to the bar

### 261227.1331
- Every line starts at column 1 like RCflac (the copy under a kept file, or the files of a group, one space in); names fit the real window width, not 79. Help shifted too

### 261227.0751
- /x byte check reads both files at once and one chunk ahead (same output as before)

### 261227.0744
- /x deletes live while it scans again (as in 261227.0633); the threaded version is dropped. /q and recycle bin fixes kept

### 261227.0720
- Skips $Recycle.Bin and System Volume Information folders

### 261227.0712
- /q hides the header, scanning line and bar unless p is given (/qf shows only the files)

### 261227.0659
- /x is much faster: threaded folder walk, no full hashing, then the byte check runs on all cores. Biggest files go first

### 261227.0633
- /u updates rcsum.exe from GitHub (like RCmux and RCflac)

### 261227.0631
- Skips .RC*.BAD folders (.RCflac.BAD, ...) and *.rcseek files (partial downloads): corrupt files and unfinished downloads are not copies

### 261226.1809
- /x header folder ends in a backslash

### 261226.1109
- /x keeps the file that comes first in Total Commander's order: name without the extension first, then the extension (so Song.flac before Song (1).flac); source order and folder depth still come first

### 261226.1036
- /x keeps the first copy found again (the cleaner-name rule of 261226.1034 is gone)

### 261226.1034
- /x keeps the cleaner name: no track number in front (12. , 01 - ), no copy number at the end ( (2)), checked after source order and folder depth; the better one now replaces the kept one when found later

### 261226.1030
- /x: a blank line under the header

### 261226.1027
- /x list: the kept file first in green, the deleted one under it in red, paths without the leading .\ and the full folder in the header
- p pauses while it runs (p again continues), s shows the summary and pauses

### 261226.0940
- Listed paths (/d groups, /x deleted and kept) never wrap: too long, the extension goes first (or part of it), then the middle is cut with ...

### 261223.1636
- /x lists the kept file each deleted one matches (= path under it)

### 261218.2343
- `/q` works like the other RC tools: quiet, with letters showing parts: `e` errors, `f` files, `p` progress, `s` summary (`/qps`). `/q` and its letters go last when joined (`/xeqs`).
- The usage line lists the switches in the same order as the switch list.

### 261218.2333
- Help lists the switches most important first (`/x`, `/d`, `/e` ...).
- Help's top line is just the name and version (the copyright line already names the author).

### 261214.1620
- A summary line at the end of `/d` and `/x`, also after `q`: files, size, deleted, freed, skipped, time.

### 261214.1615
- `/0`: empty files count as duplicates only when asked. Without it they're never listed or deleted.
- **`/x` deletes as it scans:** the folder you're in first, then its subfolders. The first copy found is kept, and every copy is checked byte by byte before it goes.
- A live status line with files scanned, deleted and freed, and the file at hand under it.
- `/d` scans folders with several threads on SSDs.
- A header line says what it's doing and where.
- `q` and `Ctrl+C` stop at every stage, including the folder scan and `/x`.
- Switches can be joined: `/xe` = `/x /e`.

### 261203.2333
- `/x` deletes duplicates and lists what it deleted; `/q` silences that list.
- The duplicate finder compares the first and last 64 KB before hashing in full, and treats 0-byte files as duplicates.
- A missing source stops it with `/d` or `/x`.

### November 2026
- First builds: hashing, checking and duplicate finding, with the RC tools colors and copyright.

---

## RCflac

### 261228.1341
- No blank line before the title (runs, help and /u).

### 261228.1308
- Deletes the rcflac.exe.old left by /u each time it runs (no delete-at-restart).

### 261228.1226
- Errors (bad frame, not FLAC, etc.) show at the right edge like "up to date".

### 261228.1133
- /u: "updated" in bright green, "up to date" in dark green.

### 261228.1129
- Help options sorted by what the tool does first, then the helpers.

### 261228.1125
- Help starts with the standard RC tools block: name and versions, copyright, GitHub link.

### 261228.1037
- Tool name in bright cyan (title, help, usage); the corrupt-files note in help is yellow.

### 261228.1031
- Usage lines in help show the switches in cyan too.

### 261228.1027
- New RC tools colors: help in color (headings white, switches and keys cyan; `/w` turns it off), "repaired" in yellow, summary numbers green, pause-line keys cyan.

### 261228.1019
- Without progress bars, no blank lines between up to date and re-encoded files.

### 261228.0953
- Files repaired with `/b` show "repaired" at the right edge of their line, like "up to date" (also with `/q` letters).

### 261228.0942
- Character widths come from the full Unicode 15.1 tables, so rare symbols and accents no longer throw off the 80-column layout.

### 261228.0938
- `/b` repairs files whose last frame can't be decoded (written wrong by old FFmpeg versions): the frame is dropped (usually about 40 ms) and the rest is re-encoded. Without `/b` they are reported as "bad last frame".
- "bad frame (CRC)" now reads "bad frame".

### 261228.0235
- `/r:bits,rate,channels,vendor` requires a format (e.g. `/r:16,44100,2,RCflac`, any part can be left out); other files are moved to `.RCflac.BAD\BITS`, `KHZ`, `CHANNELS` or `VENDOR`.

### 261228.0230
- `/i` prints `ok|bits|rate|channels|vendor|name` per file; with `/t` (`/ti`) each file is tested first and failures print `bad|...` and are left in place for the script.

### 261228.0215
- `/i`: one line per file for scripts: bits, sample rate, channels, vendor (`0 0 0 -` if it isn't FLAC). Nothing is written or moved.

### 261228.0144
- Names are measured in screen columns: accents written as separate marks take no space and CJK/emoji take two, so "up to date" stays aligned.

### 261227.1624
- The pause line also shows `s keep open`.

### 261227.1622
- Help lists what each run does first (/f, /ff, /t, /x), then what to keep, then where and how it shows, then setup.

### 261227.1621
- Help lists the options in alphabetical order, like RCmux.

### 261227.1620
- `/h`: no title line.
- The pause line also shows `q quit`.

### 261227.1325
- Names fit the console window's real width (checked for every file, so resizing works); output to a file or pipe shows full names.

### 261227.1323
- Help lists the options by how often they're used.

### 261227.1322
- No leading space: every line (output and help) starts at column 1, so names get one more character.

### 261227.1317
- Lines use the full 80 columns (was 79).

### 261226.1344
- The up to date check reads 64 KB instead of 256 KB (files with big metadata still read the rest).

### 261226.1300
- Read-ahead: while a song encodes, the next one is read from disk, and the starts of the next 8 files are read for the up to date check.
- Runs at full speed even in the background (no Windows power throttling / E-core-only scheduling).
- Larger work batches per thread, so fast cores wait less on slow ones.
- Output is bit-for-bit identical; Core unchanged.

### 261226.1235
- 24-bit and other wide audio encodes about 1.7x faster (8 samples per step, unrolled predictor). Output is bit-for-bit identical; Core unchanged.

### 261226.1229
- Faster rice size estimate (AVX2 for every partition size). Output is bit-for-bit identical; Core unchanged.
- Running it on a path inside a `.RC*.BAD` folder says so instead of doing nothing.

### 261226.1203
- Removed unused constants and data. Output unchanged.

### 261226.1153
- Skips every RC tool's bad folder (`.RC*.BAD`, e.g. `.RCseek.BAD`), not just its own.

### 261226.1146
- Long names lose only as much of `.flac` as needed (down to the dot) before being shortened in the middle.

### 261226.1140
- "up to date" lines up at the right edge again when `.flac` was dropped from a long name.

### 261226.0951
- Corrupt files go to `.RCflac.BAD` (sorts to the top). The old `RCflac.BAD` and `.BAD` folders are no longer recognized.
- Title reads `RCflac <ver>  Core <ver>` on one line; help has a blank line after it.

### 261226.0030
- The title shown when it runs also has the engine version under the program version.

### 261225.2359
- Names too long for the line drop `.flac` first, then are shortened in the middle (also on up to date lines and with the file count).

### 261224.1303
- Help shows the encoder engine version under the program version.

### 261224.1302
- Without progress bars (`/q` without `p`), a blank line separates up to date files from re-encoded ones.

### 261224.0813
- `/u` updates rcflac.exe to the latest version on GitHub, like RCmux.

### 261224.0800
- /q gets a c letter: the n/N count is shown only with /qc (default run still shows it)

### 261224.0753
- Up to date lines show the place (n/N) too

### 261224.0749
- The place (n/N) moved to the start of the line, dim, with room kept on up to date lines so names stay lined up; it fits an 80 column console

### 261224.0743
- Files that get re-encoded show their place (n/N) at the right of the name line; up to date lines don't, but still count
- Summary shows n of N files when some were skipped

### 261224.0733
- A blank line now separates a file with a progress bar from the files around it, and short results (up to date) list tight

### 261224.0727
- /w: up to date (and the other results) stay on the file's line

### 261224.0709
- Blank line between files only after a progress bar, so skipped files list tight
- With progress off (/qef) each file line is printed once, finished, with no cursor repainting

### 261224.0704
- /f re-encodes only files not made by this exact version; new /ff re-encodes everything

### 261223.2253
- Faster rice parameter search (AVX2). Output is bit-for-bit identical; engine unchanged, so files are not re-encoded.

### 261223.2221
- Help says up front that RCflac is written in x64 assembly with its own codec.

### 261223.1635
- `p` pauses and resumes; `s` keeps the window open at the end to read the summary.
- Up-to-date files show `up to date` in white at the right edge, with the name in dark green.
- Names too long for 80 columns lose `.flac` first, then are shortened in the middle.
- Bad files go to `RCflac.BAD` (old `.BAD` folders are still skipped).
- The vendor string (MediaInfo's writing library) now shows the program version. The up-to-date check still uses the engine version, so files done by 261218.1211 stay skipped.

### 261218.1211
- **Variable block size**, on by default: each 4096-sample section is split into 2048 and 1024-sample frames wherever that's smaller. 0.28% smaller files on real music, at about 2.9x the encoding time.
- **`/c` compatible mode:** fixed 4096-sample blocks, no escape codes, and 4-bit rice parameters for 16-bit audio, for older hardware players.
- **`/m` keeps metadata:** tags, pictures, cue sheets and application blocks.
- Already-done files are recognized by mode, so `/c` and default files don't get mixed up. New engine version, so existing files re-encode once.
- Help rewritten, switches ordered by use, plainer colors, and no name after RCflac in the title line.

### 261218.0203
- A FLAC that's a symlink re-encodes the real file it points to; the link stays a link (before, the link was replaced by a plain file and the real file kept the old version).

### 261214.1630
- **Faster, same files:** a 16-bit path for the predictor search (16 multiply-adds per instruction), AVX-VNNI on CPUs that have it (Alder Lake and newer), and the next chunk decoded while the threads encode the current one. Output is byte-identical to before.
- **Already-done files stay skipped across updates:** files carry an engine version that only changes when the encoder's output does, so a program update no longer re-encodes the library.
- Lines fit 80 columns: long folder and file names are shortened in the middle with `…`.
- `q` also works while skipping done files and while scanning folders.
- On a CPU without AVX2 it says the processor is too old instead of crashing.

### 261209.1830
- A 256 KB partial read makes the up-to-date check near-instant.
- `/x-` extracts to WAV, then deletes the FLAC once the WAV is written.

### December 2026 (first builds)
- Its own FLAC encoder and decoder in x64 assembly: no flac.exe or libFLAC. Smaller files than `flac -8ep`, and every frame is checked before the file is replaced.
- Strips every tag, ID3, APE, picture and padding; keeps only what playback needs. Bad files go to `.BAD`.
- WAV to FLAC (the WAV is deleted after a verified conversion, `/k` keeps it), and `/x` FLAC to WAV.
- About 3 times faster encoding through smarter search pruning, multithreaded.
- `/q` letter options like RCcopy (`/qefps`), and file names colored by result: green done, dark green already done, red bad.
- Replaces the old flac2flac.cmd.

---

## RCsixel

### 270102.0856
- First version: shows a PNG as a small picture in the terminal (Sixel), for Windows Terminal 1.22 and newer.

---

## RCcopy

### 261213.2302
- Current build.

### 261212.2038
- Uses backup and restore privileges, and retries access-denied files with a forced delete.

### November to December 2026
- Renamed from acopy.
- Copies while still scanning, with threads tuned on the fly (1 on hard drives, up to 64 on SSDs and network).
- `/m` move (quiet by default, and a same-drive folder move is one rename), `/k` keep both (`/r` too), `/n` never overwrite, `/e-` skip empty folders, `/x:` path patterns, `/w` wipe, `/b` background, `/l` log file only when asked.
- Switches combine (`/mf`, `/mqes`), SMB compression on network copies, millisecond timing and thread range in the summary, plurals, and zero counts hidden.

---

## RCdel

### 261213.2308
- Current build.

### 261212.2038
- Uses backup and restore privileges, and retries access-denied files with a forced delete.

### November 2026
- Replaces RCrd, the old folder remover.

---

## RClnk

### 261130.0741
- Current build: makes Windows shortcuts (.lnk). Renamed from alnk.

---

## RCnsp

### 261130.2142
- Cleans and compresses Switch files (.nsp, .nsz, .xci, .xcz, .nup): rebuilds a missing or bad cnmt.xml, checks NCA hashes, drops deltas, renames to `Title [TitleID] [vVersion]` from titledb, and compresses with nsz. Bad files go to `.BAD`, duplicates to `.DUPE`.
