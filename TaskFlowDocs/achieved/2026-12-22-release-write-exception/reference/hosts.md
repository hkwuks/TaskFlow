# Host verification

These v1 observations describe the superseded prompt-based design. For v2, `hooks/test-release-write-gate` exercises the same registered release session across all seven host shapes, with Codex and Gemini explicitly covered. They are synthetic events, not live user sessions.

## host-coverage/claude-code
- Evidence: `hooks/test-release-write-gate` asserts `ask` for a scoped release and denial for invalid edits. [Hook reference](https://code.claude.com/docs/en/hooks) documents PreToolUse `ask`.

## host-coverage/codex
- Evidence: `hooks/test-release-write-gate` asserts denial, because [Codex hooks](https://learn.chatgpt.com/docs/hooks) explicitly say `ask` is not supported. Existing user-issued document permit remains the fallback.

## host-coverage/codebuddy
- Evidence: `hooks/test-release-write-gate` asserts the Claude-style `ask` output; [CodeBuddy hooks](https://www.codebuddy.ai/docs/cli/hooks) document it as a user prompt.

## host-coverage/dsh
- Evidence: `hooks/test-release-write-gate` checks the bridged host output; [bridge documentation](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/experimental/hooks-claude-code/README.md) documents `ask` support.

## host-coverage/trae
- Evidence: `hooks/test-release-write-gate` asserts conservative denial; real prompt semantics were not verified.

## host-coverage/gemini
- Evidence: `hooks/test-release-write-gate` checks BeforeTool denial; no `ask` output is emitted.

## host-coverage/copilot
- Evidence: `hooks/test-release-write-gate` checks Copilot's top-level `ask`; [Copilot hooks](https://docs.github.com/en/copilot/reference/hooks-reference) state it becomes denial in cloud and autopilot modes.
