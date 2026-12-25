# Teleprompter.here plugin

A teleprompter in your chat, for Claude, ChatGPT, Claude Code and Codex. Read with your voice or at a set speed, adjust speed, text size and width, and edit and manage your scripts.

The plugin is in [`teleprompter-here`](teleprompter-here). Its [README](teleprompter-here/README.md) says what it does, what it runs and what it sends.

## Install

Claude Code:

```
claude plugin marketplace add dmytroomelian/teleprompter-plugin
claude plugin install teleprompter-here@teleprompter-here
```

Codex:

```
codex plugin marketplace add dmytroomelian/teleprompter-plugin
codex plugin add teleprompter-here@teleprompter-here
```

## OpenAI package

`sh openai/pack.sh teleprompter-here.zip` builds the ZIP for OpenAI's plugin directory from the same skills.

## Test

```
python3 -m unittest discover tests
```
