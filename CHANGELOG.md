# Changelog

What changed in the RC tools, newest first. Versions are the build's date and time, `yymmdd.hhmm`.

Older entries are the highlights, gathered from the build notes, so not every build has its own line. From now on every build gets one.

- [RCseek](#rcseek)
- [RCmux](#rcmux)
- [RCsum](#rcsum)
- [RCflac](#rcflac)
- [RCcopy](#rccopy)
- [RCdel](#rcdel)
- [RClnk](#rclnk)
- [RCnsp](#rcnsp)

---

## RCseek

### 261219.2351
- Start: the window is redrawn while the saved lists load, and the title says "loading..." until they are in, so it no longer looks locked up

### 261219.2316
- Hover tips wrap and stay on screen: long paths are no longer cut off at the screen edge

### 261219.2306
- Chat: when someone asks for a word to prove you're human (ProveIt: ... type "word"), an Answer button sends it

### 261219.2201
- Notes: double-click the Folder / file column to edit the path; click a header to sort (Size etc.)
- Search list: a person's row shows the size, quality and length that place it; song status counts only what the list shows ("N hidden by filters")
- Transfers: a person's row sorts by what it shows (Done, Size, Status...); looking up downloads is fast on big lists (no more freezing)

### 261219.2058
- Uploads that fail (can't connect, user gone, no response, turned away) stay in Transfers with the reason instead of vanishing

### 261219.2047
- Clear finished transfers now clears downloads only; uploads stay in Transfers

### 261219.1922
- Chat: green only for a real right answer to the human check, and only until you look at it; people let through by hand don't turn green.

### 261219.1358
- Right-click: Add user to Notes sits with Add folder / Add file to Notes.
- Notes: columns auto-fit like everywhere else.

### 261219.1348
- Add folder to Notes / Add file to Notes on the right-click menus of Transfers, Search, the Search list and Browse; Download on a file in Notes gets just that file.

### 261219.1213
- Chat: someone who passes the human check stays at the top of the Human check only section, in green and unread, and lights the Chat tab (it used to just close).

### 261219.1109
- Stats, Busy: Pie charts (downloads and uploads side by side, one slice per hour/day; hover a slice for its numbers).

### 261219.1103
- Search: Stop stops (nothing kept in the background); Continue takes results in again.

### 261219.1059
- Search: Stop stops for good; nothing more is taken in.
- Settings: "They must share at least N files" to download from you (buddies and people you let through never counted).
- Stats, Busy: hover a bar or point for its downloads and uploads.

### 261219.1005
- Search list: a double-clicked song or person changes color right away, also while picked, like Transfers.

### 261219.0952
- Transfers: a person's average speed shows dimmed (hover says so) instead of in brackets; Slots shows in use / how many, like 2 / 3.

### 261219.0033
- Search: hover Filter, Types or Hide for what was used there before (right-click an entry to delete it); the arrow buttons are gone. Types adds images. Filter off grays out its whole row and really turns every filter off. A | before Free slot.
- Search list: the Search filters (like -16/48) apply to the copies, and only hide them. Drag the bar between the lists. Right-click shows Download (Cancel too when something's on its way). F5 searches again. Tab and picked song remembered after a restart.
- Browse: the Filter words apply too.

### 261219.0010
- Human check: the first daily reminder goes plain; "Reminder (n of N)" starts from the second.
- Transfers: Started and Speed columns wide enough for the date and the average speed.
- Search list: copies grouped by person with an arrow, like Transfers; columns auto-fit; hover shows cut-off text in every list; "Removed from Transfers" status.

### 261218.1338
- Search: Types list trimmed to flac, mp3, 7z zip rar, Any type; history buttons use a down arrow like the search box.

### 261218.1300
- **Search: Stop / Continue.** A Stop button next to Search (or Esc in the results) stops a tab from taking in more results. What still comes in is kept aside, and Continue (or Search again with the same words) adds it.
- **Search: Types history.** A small button by Types lists the types you used before, plus handy sets: flac, mp3, flac wav aiff, epub mobi azw3 pdf (ebooks), mkv mp4 avi, zip rar 7z, Any type.

### 261218.1245
- **Their average speed** (from the Soulseek server): on Browse's top line, and in Transfers' Speed column for downloads that aren't moving, in brackets, like "(1.2 MB/s)". Search and the Search list already had it.

### 261218.1235
- **Human check message:** the last line now just says "(Asked by RCseek: github link)".

### 261218.1232
- **Status bar:** shows your public IP next to your name, as the Soulseek server sees it.

### 261218.1228
- **Uploads you retried or let through** stay that way after a restart or update, even ones cut off mid-transfer when RCseek closed. When their client asks for the same file again, it goes with no question.

### 261218.1224
- **Search:** just @user (like @offhook) opens their files in Browse. @user words still searches only their files.
- **Esc** clears every find and search box that has an x (Search, Find in transfers, Find in chats, Browse, the filters).

### 261218.1221
- **Find in chats:** stop typing and it goes straight to the first chat with it (a name match first), scrolls the list to it, and puts the place it's said in view. Enter keeps going.
- **Human check only:** RCseek's own daily reminders no longer move a chat to the top, so the newest people stay on top. A wrong answer's "Not quite" no longer takes a chat out of the section.

### 261218.1217
- **Uploads: Send now.** Right-click an upload that's waiting and pick Send now: it starts right away, past the slots and the one-at-a-time rule. On a person's row it sends everything of theirs that's waiting. It lets them past the human check too.
- **Uploads: stalled ones give up their slot.** An upload with nothing moving for 30 seconds (even a retried one) goes back in line, and the next person gets the slot. It waits 2 minutes before it can have a slot again.
- **Check for updates now:** if there's a newer RCseek, it downloads, goes in, and RCseek restarts. No extra click.

### 261218.1212
- **Chat:** Find in chats (Ctrl+F), above the chat list. It looks for a name or words in every open chat, and chats without it go dim. Enter goes to the next place it's said, through each chat and on to the next one; Shift+Enter goes back. Esc or the x clears it.
- **Transfers:** Slots on the uploads line, with up/down arrows. It's the same setting as in Settings and is saved at once.

### 261218.1107
- **Stats:** They took, I took, Browsing and Chat have a switch row for their two lists (like "Who took (12) · What they took (13)"), so only one list shows at a time. Each tab remembers its list, and Stats remembers the tab, even after a restart.
- **Right-click a person anywhere:** User stats sits under User info and opens their page on Stats.

### 261218.1058
- **Transfers:** sorting by Speed or Time keeps what's moving on top, both ways round, in uploads and downloads.
- **Update:** the new copy waits 30 seconds for the old one to close again (was 5 minutes).

### 261218.0216
- **Stats:** new Busy tab with charts of downloads (blue) and uploads (green):
  - by hour of day, by weekday, the last 30 days, or the last 48 hours
  - by size or by number of files
  - as bars or lines
  - with totals and the busiest time; the choices are remembered
- **Transfers:** the top lines show just what's moving, what's waiting, and Today (the list total is gone).
- **Update:** fixed the new version sometimes not opening after "Update and restart"; it now waits for the old one to finish closing.

### 261218.0208
- **Chat:** right-click a person's chat: Delete (was Close). Rooms keep Leave room.

### 261218.0126
- **Transfers:** a download that tries again on its own shows when, counting down: "User offline, retry in 1:45".
- **Transfers:** the status no longer repeats itself ("User offline: User offline").
- Corrected the docs: Pass human check only lets through what they have waiting at that moment, not everything later.

### 261218.0116
- **Human check: daily free share.** Until someone answers, they still get up to 50 files and 5 GB a day with no question (set it in Settings, beside Human check).
  - Anything past that waits for their answer, or for the next day's share, which lets it through on its own.
  - Answering lets them in for good, with no limit. Pass human check only lets through what they have waiting at that moment.
  - Set files to 0 to make everyone new answer first, like before.
  - Kept across restarts in data\rcseek.allow.

### 261218.0006
- **Chat:** Pass human check and Ask human check again only show for people who got the human check and haven't passed it.
- **Search list:** fixed a double line in the right-click menu.

### 261217.2124
- Download folder is gone from every right-click menu. Download does it: on an album or folder it gets all of it.

### 261217.2122
- **Search:** switching By user or Open keeps the files you picked picked and scrolls to them.

### 261217.2055
- Hovering Find in this user's files (Browse) and the Search filter, Types and Hide boxes shows an x that clears them, like the search box and Find in transfers.

### 261217.2052
- **Browse:** remembers the folder you were on for each person, even after a restart.

### 261217.2046
- **Browse:** an artist folder whose own entry has no files now lists its albums on the right too (it showed nothing).
- **Browse:** the file list's right-click has just Download (no Download folder).

### 261217.2040
- **Transfers:** the Colors? tip no longer explains Queued.

### 261217.2037
- **Search list:** right-click shows Cancel downloads only when a picked song has something on its way; otherwise it shows Download all copies.
- **Search list:** the song you clicked stays plainly picked while you look at its copies below.
- **Browse:** clicking a folder with no files of its own (like the top one) lists its albums on the right, with size and file count. Double-click one to open it, or right-click to download it.

### 261217.1950
- **Search:** right-click has Cancel download for files still on their way (an album row cancels its whole folder). Double-clicking them cancels too. Ctrl+Z brings them back.
- **Human check:** if there's no answer, the question goes out again a day later, up to the number set in Settings next to Human check (3 by default). The last one says "Final reminder". Asking for a file starts the day over. After the final reminder there are no more automatic ones, but asking for files still sends the question (at most once an hour).
- **Chat:** right-click the Human check only title to remove every chat that got the final reminder and still no answer. Ctrl+Z brings them back.
- **Chat:** the second line of a message is indented one more space.
- Fixed: the human check's "asked again" count was lost on restart.

### 261217.1530
- **Search:** picking a past search from the list just puts it in the box so you can change it. Press Enter to search, or right-click it on the start page and pick Search.
- **Search:** the tab strip's < > arrows no longer blink when the mouse is near them while results are counting.
- **Search:** an album row's right-click shows just Download, which gets the whole folder.

### 261217.1425
- **Search list:** double-clicking a song that's already on its way cancels it. Double-click again, or press Ctrl+Z, to get it back.
- **Ctrl+Z** now also undoes downloads removed in Transfers, downloads cancelled in the Search list, and Search list downloads you just started.
- **Chat:** right-click a person (or several) and pick Ask human check again. The message says which time it is ("Asking again (3rd time)").
- **Search list:** Download is back on album rows.

### 261217.1251
- **Chat:** only someone else talking turns the Chat tab blue. Your own messages, like the human check question, don't.
- **Chat:** hover over a chat to get an x at the far right that closes it.
- **Chat:** Ctrl+click or Shift+click picks several chats. Right-click to pass the human check, add to buddies, block or close all of them. Del closes them all, and Ctrl+Z brings them all back.
- **Search list:** right-click on an album row only shows Download folder, since Download did the same thing there.

### 261217.1033
- **Chat:** unread chats stay unread (and the Chat tab stays blue) after a restart.

### 261217.1015
- **Chat:** fixed other tabs showing through the chat box (from 261217.0935). The chat box is also drawn whole every time you go to the Chat tab, so lines don't go missing.

### 261217.0941
- **Settings:** shows when your shares were last scanned, under the sharing count.

### 261217.0938
- **Settings:** the Clear search history button is gone, so it can't be hit by accident. To clear it, right-click a past search on the Search tab and pick Clear history.

### 261217.0935
- **Chat:** the Human check only section lists the newest first.
- **Chat:** fixed lines going blank or missing until you highlight them.
- **Pass human check** (or Retry on a held upload) only lets through the files they have waiting now. Anything they ask for later still waits for their answer.
- **Transfers:** right-click no longer has All stats (use the Stats tab).

### 261217.0838
- **Stats** has its own tab, right before Log (the Stats button on Log is gone).
- **Settings > Clear finished transfers:** finished downloads and uploads leave Transfers on their own, 10 seconds after they're done.
- **Transfers > Today** keeps its own count for the day (saved, so it survives restarts and clearing the list), and starts over at midnight.
- **Human check:** once someone passes and gets the "you're in line" message, a chat that was nothing but the human check closes on its own.
- **Chat:** a chat closing in the background no longer switches the one you're reading.

### 261217.0803
- **Transfers:** Downloads and Uploads each show just **Today** (files and size), always; the All time totals are gone from there (they're still under Log > Stats).

### 261217.0756
- **Human check fix:** a question that was made while offline or banned and then lost in a restart was counted as asked, so those people never got it and their downloads waited forever. A question now counts as asked only once it has really been sent; any that never went out are sent within 20 seconds of being online.
- **Update ready:** the white note in RCseek's icon blinks green, on the title bar and the taskbar; no more big green dot.
- **Uploads:** one slot per person, always. Free slots are no longer handed to someone who already has one.
- **Downloads:** Retry on one file no longer knocks that person's other queued files back to "offline" when the connection to them fails; only the files that were waiting on that connection are retried.

### 261217.0322
- **Ctrl+Z** brings back the last thing you closed or removed: search tabs (in their old spot), chats (text and all; a room is joined again), Search list songs and Notes. In a text box with typing to undo, Ctrl+Z undoes the typing first.
- **Human check:** asked once per person, no time limit: they can answer days later, even after restarts. A wrong answer gets one short "not quite" and the same question stays open; nothing is turned away. A right answer puts everything they asked for back in line.
- **Uploads you retry** are remembered across a restart, still in line, and so is "never stopped for speed" for those people.
- **Downloads** show an **All time** total too (files, size, how many people).
- **Search tabs:** the strip past the last tab is plain background, and the scroll arrows are plain < > without boxes (dim when there's nowhere to go).

### 261217.0256
- **Updates:** when a new version is ready, the RCseek icon at the top left of the window blinks (the dot at the bottom is gone). Click the icon for **Update to ... and restart**.
- **The icon's menu** (click it, Alt+Space, or right-click the title bar) is RCseek's own now: Update / Check for updates now, and Quit RCseek. Windows' Restore, Move, Size and so on are gone from it.
- **The window can't get lost off-screen:** at start, after you drag it, and when a monitor is unplugged or changed, it's moved back so the title bar is on a screen.
- **Chat:** @server (Soulseek's own messages, like a ban notice) is red in the chat list and in the chat.
- **Chat:** no second date line for the same day after a restart.

### 261217.0239
- **Updates:** RCseek checks GitHub every half hour (was every 6 hours), and the icon menu has **Check for updates now**. When one is downloaded, the Log says so and the green light shows at the bottom left.
- **Chat:** the chat box is fully redrawn when a line comes in, when you scroll and when it's shown, so lines don't go missing until you select them.
- **Chat:** human-check-only chats don't turn the Chat tab blue or flash the taskbar; only real messages do.

### 261217.0236
- **No more server bans from RCseek itself:**
  - Its own PMs (human check, "you're in line", retries) go out one every 3 seconds, and the same words never go to the same person twice within 10 minutes. Retrying a pile of uploads used to send one PM per line, which looks like a flood to the server.
  - At login and on **Retry failed**, downloads are asked for a few people a second instead of all at once.
  - If the server does ban the account, RCseek says so in the Log with the time it'll be over, and doesn't try to connect until then (trying earlier only starts the ban over).
- **Retry on an upload** that was stopped for speed, failed or turned away now puts it straight back in line and sends it on its own, instead of waiting for them to ask again.

### 261217.0219
- **Search:** hover the "(N hidden)" count to see why they're hidden (Types, 16/24-bit, Hide words, Free slot, blocked users...); right-click it to **Show hidden** (turns Filter off) or hide them again.
- **Search tabs:** closing tabs or widening the window scrolls the tab strip back, so there's no empty gap on the left or arrows that aren't needed.

### 261216.2320
- **Search list**
  - Double-click a song (or right-click **Download all copies**) downloads every copy found, for every picked song.
  - Click and drag over rows to pick them, like every other list. Nothing re-sorts, refits or deselects while you pick: rows update in place, copies found while you look go at the end, and the top list only sorts when you click a column or add songs.
  - Picking any number of copies works (it used to drop all but 10).
  - Right-click **Cancel downloads** / **Cancel download** takes them out of Transfers so the copies can be picked again.
  - The Copies and Got columns are gone: a copy's color says it all, the same as Search (blue asked for, orange coming in, green here, red failed).
  - Search's **Hide** words apply to the Search list too.
  - **Paste songs** (button, Ctrl+V or right-click) pastes copied text straight in, with no box; files, folders and .txt / .m3u lists copied in Explorer still work. The status line says what happened ("12 songs added, 3 already on the list").
  - Song lists (.txt, .m3u) put in RCseek's own folder are read within 30 seconds, then go to the Recycle Bin.
- **Human check:** no 10-minute limit: what someone asked for waits until they answer or you let them through. Held requests and open questions survive a restart, and Retry / Pass human check puts everything they asked for back in line, even from before a restart.
- **Update light:** a blinking green light at the bottom left when a newer rcseek.exe_ is ready (from GitHub or put there by you). Click it to update and restart.
- **Status bar:** shares now show audio, video and total; right-click it for **Rescan shares**.
- **Transfers:** a **Today** total (files and size) for downloads and uploads, and a **Colors?** key by the find box.
- **Chat:** a date line whenever the day changes. A chat that starts with "hi" no longer lands in Human check only.
- **Log:** dates on every line, the whole log is kept in data\rcseek.log and reloaded at start, and **Newest on top**.
- **Settings:** the slow-upload line is just "Stop uploads slower than __ KB/s" (details in its tooltip); the Minimize / X button shows its choices in color.

### 261216.1951
- **Open chats: newest on top.** A new chat goes to the top of the list, a new human-check-only chat to the top of its section, and a chat that leaves that section (someone said something real) goes to the top.

### 261216.1946
- **Chat:** private chats that are nothing but the human check (the question, their letter, the "wants" lines and RCseek's own replies) go in their own **Human check only** section at the bottom of Open chats, newest last. As soon as they or you say anything else, the chat moves up with the rest. New chats now always go at the end of the list, above that section.

### 261216.1932
- **Chat:** the chat box fills its background with the chat color itself, so it never shows white blocks.

### 261216.1931
- **Chat:** the whole chat box is redrawn when a line comes in, so it no longer leaves blank lines and leftover bits of text.

### 261216.1921
- **Pass human check** always PMs them that they can download now, even when nothing of theirs is left in Transfers.

### 261216.1843
- **Tooltips on every right-click menu item** (they follow the Show tooltips setting).
- Plainer menu names: **Pass human check** (was Let through the human check), **Stop coloring this chat** / **Color this chat again** (was Forget).

### 261216.1802
- **Human check:** right-click a private chat for **Let through the human check** (for someone who clearly is a person but can't answer, like a language barrier). People who never answered, or answered wrong, now stay in Uploads as Aborted with the reason instead of vanishing; **Retry** on that line lets them through and tells them to ask again.
- **Start with Windows** opens RCseek straight to the tray when minimize or X is set to the tray.
- **Settings:** shorter checkbox labels (the details are in the tooltips), and checkboxes and buttons are only as wide as their words.
- **Chat:** a message with more than one line shows each line under the first, so the human check's "(Asked by RCseek...)" is on its own line in your own chat too.

### 261215.2255
- **Open chats colors:** a room or chat turns green when you talk there, and orange when someone answers after you. Right-click **Forget** puts it back to plain color and stops tracking it for good (the same menu turns it back on).
- **Favorite rooms** (right-click in the rooms list or the open chats): shown in purple and listed first.
- **Hide room** in the rooms list's right-click menu: it's never listed again ("Show the hidden rooms again" brings them back).
- The human check's "(Asked by RCseek...)" is on its own line.

### 261215.2218
- When someone is asked the human check, your chat with them shows each file they asked for ("-- wants Music\Pop\song.flac").

### 261215.2204
- **Chat colors:** your own name is green, buddies are in their color, everyone else in blue, and times and notices are dimmed.

### 261215.0244
- **Notes** (was Remembered) is a tab for good, next to the Search list; the Remembered button on the Search page is gone. Menus say "Add album to Notes", "Add user to Notes..." and "Edit note in Notes...".
- The Search list tab sits next to Search.
- The rooms list has a right-click menu: Join room, Refresh room list.
- Leftover code for removed buttons taken out.

### 261215.0227
- **Browse says when it can't:** if the person is offline, can't be reached, or doesn't answer within 2 minutes, the Browse status line says so ("Couldn't get name's files: User offline") instead of sitting on "Requesting file list...". It's in the Log too.

### 261215.0219
- **Paste songs** on the Search list's right-click menu, anywhere in the list, empty space included.

### 261215.0216
- The human check's row is 6 letters now, like `e f g _ i j`.

### 261215.0159
- **Fix:** Paste songs works again when the clipboard holds a copied file that isn't music (an exe, a zip...). Only music files, folders and lists are taken from copied files; anything else opens the paste box as before.

### 261215.0141
- **Human check is a missing letter now**, easier than a sum: 10 letters of the alphabet in a row with one left out (like `a b c _ e f g h i j`), and they reply with the letter. "e", "E." and "it's e" all count.

### 261215.0134
- Lists keep their column widths when they're empty, instead of shrinking to the headings (the Search list's copies, when a song has none).

### 261215.0128
- A .txt or .m3u list dropped or pasted on the Search list goes to the Recycle Bin once it's read. Music files and folders are never touched.

### 261215.0126
- **Search list takes files:** files or folders copied in Explorer or Total Commander paste in as songs (the button or Ctrl+V), and files, folders, .m3u and .txt lists can be dropped on it. A folder adds every music file in it and under it; track numbers, paths and endings are tidied away.

### 261215.0118
- **Retry** on an upload waiting for the human check lets that person through without answering: their files go into the upload line, and they're told by PM.

### 261215.0114
- The human check's sums are small now: numbers from 1 to 20, like 1 + 9, 12 - 5 or 8 + 14.

### 261215.0110
- The PMs RCseek sends by itself (the human check question, its thanks, slow-upload notices, retry notices) now show in your Chat too.
- The human check question says it comes from RCseek, with a link to get it.
- The human check takes the first number in the reply, so "it's 795" or "795." count.

### 261215.0108
- **Start with Windows** follows RCseek when you move it: the startup entry is updated to wherever rcseek.exe is now.

### 261215.0105
- **Updates itself from GitHub:** half a minute after starting and then every 6 hours, RCseek looks for a newer RCseek release here. A newer one is downloaded next to it as `rcseek.exe_`, checked, and goes in the next time RCseek starts (or right away from the icon menu's **Update**). Turn it off in Settings: **Get new versions of RCseek from GitHub on their own**.

### 261215.0011
- Tooltips on every button, box and checkbox, with a **Show tooltips** checkbox in Settings to turn them off.
- Your GitHub page and a "Found a bug or have a great idea?" link on the start screen, in Settings and in the exe's properties.
- **Human check** (Settings, off by default): someone new answers a sum by PM (plus or minus) before you upload to them. A wrong answer gets one more try; a wrong second answer or no answer in 10 minutes denies their files. Buddies, Remembered users and anyone who passed are never asked.
- **Updating:** put a newer build next to rcseek.exe as `rcseek.exe_`. RCseek switches to it when it starts, or from **Update to ... and restart** on the window's icon menu.
- **Search list** (was Song list):
  - A tab for good, next to Search.
  - **Search again** button, and dead songs (none found, or every copy failed) searched again about once a day, each at its own random time.
  - Songs you already have in FLAC in your shares are left off when pasted.
  - **Started** and **Last searched** columns; the Biggest column is gone.
  - Every column sorts; sorting by Status keeps the groups apart.
  - A song you've got stays on the list while you're looking at it, so you can pick more copies.
  - Shows what Transfers says about each copy (queued, failed and why), and the copy is freed if you remove its download.
  - Only copies whose file name has the song's title count (an album search no longer brings every track).
  - The 16-bit and 24-bit filters apply, and up to 100 copies are kept per song.
  - Double-clicking a song downloads its best copy.
- Transfers: speed is averaged over 5 seconds, so a quiet second no longer shows 0.
- Browse: no more "Not responding" when opening a big user's files.
- Upload retry on a slow-cut upload lets that person download again without being judged for speed, and tells them by PM.

### 261214.1748
- The × that clears the search and browse boxes shows only while the mouse is over the box.
- The uploads list no longer disappears when another tab is open.
- The minimum upload speed is set in KB/s, like every other speed.
- Settings and Log tabs are words again (no icons).
- Shared-folder scans run at low priority, so the window stays usable while scanning.
- Browsing a big user is quicker to draw, and saving their list happens in the background.
- A hang logger writes where RCseek got stuck to `data\rcseek.hang`, so freezes can be tracked down.

### December 2026 (earlier builds)
- **Search:** `@user words` searches only that person's files; a Video checkbox; "By user" grouping; a filter history; the count shows files, users and how many are hidden.
- **Search and browse boxes:** a × to clear them, and right-click or Shift+Del to remove an entry from the history.
- **Browse:** filters apply to the folder tree too; folders are colored by what you've got (green), failed (red) and partly got (orange); right-click Cancel, Remember, Search for this album, Search only this user.
- **Transfers:** find box (Ctrl+F), Retry failed, movie files in their own color, slow uploads' speed in orange, transferring rows first when sorted by speed, a wider time column, and the full folder on hover. Download and upload columns line up in combined view.
- **Upload speed limit:** uploads slower than the minimum over a minute are stopped, the person is told why by PM, and they're held off for half an hour. One line per file per person: asking twice doesn't queue it twice.
- **Partial files** go in a hidden `.incomplete` folder, named `name.ext.<id>.rcseek`, and the folder is removed when empty.
- **Remember people** with your own notes (great speeds, etc.), from any right-click on a user.
- **Settings:** shared folders sorted and typeable; one button for Minimize/X to tray; one Connect/Disconnect button that reconnects by itself when you change the login; automatic rescan every 1, 6 or 24 hours; on first run it opens Settings with the missing login in red.
- A blinking red dot in the status bar when offline; click it to get to Connect.
- Only one RCseek at a time: starting it again brings the running one up.
- **Quit RCseek** on the window's icon menu, even when X goes to the tray.
- Chat remembers the last room or person you were on.
- Everything is saved when Windows shuts down.
- The stats window off the Log page; your own user info (description and picture) set in Settings.

### November 2026
- First builds: a native Win32 Soulseek client in C. Search and download, sharing and uploads, browsing a user's files, and chat and rooms.
- How long each transfer took, the Done column sized to fit, and right-click user info.

---

## RCmux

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
