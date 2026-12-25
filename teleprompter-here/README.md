# Teleprompter.here

A teleprompter in your chat. Open a script, read it with your voice or at a set speed, and edit and manage your scripts without leaving the conversation.

## What it does

**Read.** The text follows your voice and waits when you stop, or scrolls at a steady speed. If you skip a line or repeat one, it finds you again. Tap any word to start from there. You see how much time is left and how fast you speak.

**Adjust.** Sliders set the scrolling speed, text size and text width. You can mirror the text for teleprompter glass or go full screen.

**Edit.** Change the script in the panel. The word count and reading time update as you type. Your assistant sees the new version, so "make the ending shorter" works on what you wrote.

**Manage.** Scripts you open are saved on your device. Open, rename, duplicate or delete them, or start a new one.

**Write to a time.** Give your assistant notes or a topic and a length. It writes the script, times it at your pace and adjusts it to fit.

## Try it

- "Open this script in the teleprompter."
- "Make the text bigger and scroll at 120 words a minute."
- "Write a 60-second script about our launch and open it in the teleprompter."
- "Cut my script to three minutes."

## Install

In Claude Code:

```
/plugin install teleprompter-here --marketplace dmytroomelian/teleprompter-plugin
```

In Codex:

```
codex plugin marketplace add dmytroomelian/teleprompter-plugin
codex plugin add teleprompter-here@teleprompter-here
```

## Where it works

| Where you are | What you get |
| --- | --- |
| Apps that show panels and allow the microphone | The teleprompter in the conversation, following your voice |
| Apps that keep the microphone off in panels | The teleprompter in the conversation, with a button that opens it in your browser to listen |
| Terminals, such as Claude Code or the Codex CLI | The teleprompter in your browser |

Voice following works best in English. Other languages written with Latin letters can drift. Scripts in other writing systems scroll at a steady speed, and so can any script if you prefer that.

## Controls

| Control | Where | Key |
| --- | --- | --- |
| Start or pause | The large button | Space |
| Follow my voice, or scroll at a steady speed | **My voice**, **Steady** | |
| Scrolling speed | **Speed** | Up, Down |
| Text size | **Text size** | +, − |
| Text width | **Text width**, on wider screens | |
| Next or previous line | Tap a word | Right, Left |
| Mirror, for teleprompter glass | Top right | M |
| Full screen | Top right | F |
| Start over | **Start over**, when paused | Home |

Text in `[square brackets]` is a cue: it is shown but not read or counted. `[pause]` holds a steady scroll for one second.

## What it saves and sends

- **Your voice stays on your device.** The page compares the sound with your script as you read. It does not record, keep or send the sound.
- **Your saved scripts and settings stay on your device**, in the storage of the app or browser you use. They don't sync, and some apps start each chat with an empty list. Delete a script in the **Scripts** tab to remove it.
- **Your script goes to teleprompter.here when your assistant opens the panel or times a script.** The plugin's server, `https://teleprompter.here/mcp`, counts the words and returns the result. It does not store or log the text. It needs no account.
- **Your assistant sees the script you edit or open in the panel**, so that it can help with it. It doesn't see the rest of your saved scripts.
- **In a browser, your script stays in the browser.** It travels in the part of the link after the `#`, which browsers don't send to websites. The link holds the whole script, so share it only with people who may read it. You can also write or paste a script at [teleprompter.here/read](https://teleprompter.here/read).

The plugin installs no programs on your computer and collects nothing else. Your assistant handles your conversation under its own terms.

## If something doesn't work

- **"This app keeps the microphone off in panels."** Press **Open in my browser**.
- **"The microphone is blocked for this page."** Allow the microphone in your browser's address bar, then try again.
- **"I can't hear you yet."** Check that the right microphone is selected and not muted.
- **It lost your place.** Tap the word you are on.
- **A saved script is missing.** Scripts are saved per app and browser. Look in the one where you opened it.
- **Nothing opens from a terminal.** Paste your script at [teleprompter.here/read](https://teleprompter.here/read).

## Help

Email [support@teleprompter.here](mailto:support@teleprompter.here), or see the [privacy policy](https://teleprompter.here/privacy) and [terms](https://teleprompter.here/terms).
