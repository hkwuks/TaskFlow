# Version selection host evidence

The isolated installation Git repository published an annotated v9.8.7 tag and then advanced its default branch to plugin version 9.8.8. The tagged catalog carried exactly one Git selector, ref v9.8.7.

## host-coverage/claude-code

- Evidence: Claude Code 2.1.311 registered the marketplace using the Git URL with a tag fragment and installed version 9.8.7. The cached manifest matched the tagged version.

## host-coverage/codex

- Evidence: Codex CLI 0.167.2 registered the market using --ref v9.8.7 and installed version 9.8.7. The cached manifest matched the tagged version.

## host-coverage/codebuddy

- Evidence: CodeBuddy CLI 2.188.1 accepted the checked-out v9.8.7 market as a local directory and installed version 9.8.7. The cached manifest matched the tagged version.
- Limitation: Adding a remote market URL with a tag fragment failed in this setup.

## host-coverage/dsh

- Evidence: A checkout made from the public v1.3.0 tag contained package version 1.3.0 and the dsh bundle patch. The documented local-package path uses the selected checkout.
- Limitation: dsh was unavailable for a live install in this environment.

## host-coverage/trae

- Evidence: The v1.3.0 tag checkout contained the Trae hook configuration and TaskFlow Skill. The documented copy path takes both from the selected version checkout.
- Limitation: The Trae runtime was not launched.
