# Compatibility

| Use | What has been checked |
|---|---|
| Core Skills | Twelve self-contained Markdown procedures, with optional local references and templates. Read them directly or supply them to a coding agent. No specific tool names are required. |
| Installer and validator | Python 3.10+ standard-library code, exercised with Python 3.14 on Linux. Git is required for the example checkout and tests. |
| Hermes Agent | Tested on Linux with Hermes v1.1.2. [Integration tests](../integrations/hermes/check.py) check actual Skill resolution, isolation between profiles, linked files and removal. The optional inspector uses Hermes internals and may need changes on other releases. |
| Other agents | No integration has been verified for Claude Code, Codex, Cursor or GitHub Copilot. Reading a procedure manually is different from automatic discovery, precedence, permissions or execution. |

The [guidance procedures](../guidance/) are optional. The installer targets Hermes project Skills only. No scripts run when you read a Core Skill. None of these checks measures model quality or guarantees compliance with the instructions.
