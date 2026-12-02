# Research evidence host checks

The fixture called the shared evidence checker against the same marked task through the relevant launch forms. A separate focused fixture exercised real approval and completion commands. No live Agent session was launched.

## host-coverage/claude-code

- Evidence: On Windows, the cmd wrapper forwarded the marked task directory to the shared checker and returned exit 0.
- Limitation: No new Claude Code conversation was used.

## host-coverage/codex

- Evidence: The Windows launcher handled the same marked task and returned exit 0. The validator reads the shared task directory.
- Limitation: No new Codex conversation was used.

## host-coverage/codebuddy

- Evidence: Direct Bash execution validated the marked task and returned exit 0.
- Limitation: Direct command evidence covers the shared workflow, not the host's event dispatch.

## host-coverage/dsh

- Evidence: The launcher was called through Bash using the same marked task and returned exit 0.
- Limitation: No new dsh Agent session was used.

## host-coverage/trae

- Evidence: The launcher was called directly from Bash with an explicit marked task path and returned exit 0.
- Limitation: The verification was of the shared manual workflow.
