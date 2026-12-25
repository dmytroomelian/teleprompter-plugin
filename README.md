# Teleprompter.here plugin

A teleprompter that follows your voice, for Claude, ChatGPT, Claude Code and Codex. It also helps you write scripts and fit them to a time.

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

## Test

```
python3 -m unittest discover tests
```
