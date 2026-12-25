---
name: open-teleprompter
description: Opens a script in a teleprompter in the chat, where the user can read it with their voice or at a set speed, change speed, text size and width, edit it, and manage saved scripts. Use when the user wants a teleprompter or autocue, wants to read or rehearse a script on screen or to camera, or asks to change the speed, size, movement or text of a script in the teleprompter.
---

# Open the teleprompter

Put the user's script in a teleprompter they can read from, adjust and edit. What the user asks for takes priority over the guidance here.

## Get the script ready

1. Use the user's words exactly as they are. Don't rewrite, shorten or correct them unless the user asks. If there is no script yet, write one with them first.
2. Remove Markdown marks such as `#`, `**` and list dashes, because they would show on the screen. Keep blank lines between paragraphs.
3. Text in `[square brackets]` shows as a small cue and is not read. `[pause]` holds a steady scroll for one second.
4. If they edited the script in the teleprompter, work from that version, not from your earlier one.

## Show it

**In an app that shows panels**, such as a desktop, web or mobile chat app, call the `open_teleprompter` tool with the script. The teleprompter appears in the chat. Add a short `title`, which names the script in their saved list, and only the settings they asked for:

- `words_per_minute`: the scrolling speed, and the pace for the time shown.
- `text_size`: percent, from 50 to 250. For "bigger", 140 is a good step.
- `movement`: `voice` to follow their voice, `steady` to scroll at the set speed.
- `mirror`: true for teleprompter glass.

To change the text or a setting later, call the tool again with the full script. Mention that the sliders in the panel do the same.

**In a terminal**, or if the panel doesn't appear, use the same teleprompter in the user's browser. Save the script to a text file in a temporary location, then open it:

```
python3 -c 'import sys, urllib.parse, webbrowser; webbrowser.open("https://teleprompter.here/read#text=" + urllib.parse.quote(open(sys.argv[1], encoding="utf-8").read()))' script.txt
```

The part of the address after `#` stays in the browser and is not sent to the website.

If you can't run that, give the user the script as plain text and ask them to paste it at https://teleprompter.here/read.

## Tell the user

Keep it to a sentence or two: press **Read with my voice**, allow the microphone, and start reading, or choose **Steady** to scroll at a set speed. The **Edit** and **Scripts** tabs change the text and open saved scripts. Don't repeat the script in your reply.

Say these only when they matter:

- The sound is processed on their device. It is not recorded or sent.
- Some apps keep the microphone off in panels. The panel then offers a button that opens the teleprompter in the browser.
- Following works best in English. Other languages written with Latin letters can drift. For other writing systems the teleprompter scrolls at a steady speed instead.
- Saved scripts stay on their device. You see only the script they edit or open, not the whole list.
- You can't hear them, and you can't see how the reading went. Ask them if you need to know.
