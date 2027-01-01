# Changelog

## 1.2.0 — Engineering Skills

- Renamed the public project and moved the twelve unchanged Core Skill names to stable `skills/` paths. Git tags and releases identify versions.
- Removed named-agent, machine and tool assumptions from Core procedures. The two optional guides are now `ask-engineering` and `setup-engineering`.
- Added a standalone validator, profile-selectable Hermes inspector and isolated integration test. The installer now writes `.hermes/skills/engineering-skills/` and does not replace older copies.
- [Migration and rollback](docs/getting-started.md#upgrade-from-10-or-11) · [Compatibility](docs/compatibility.md).

## 1.1.0

Added `friction-log` with qualification examples, duplicate checks, a report format and an optional issue draft. No automatic issue creation.

## 1.0.0

Introduced eleven project workflows, reversible setup, a guidance procedure and worked examples.
