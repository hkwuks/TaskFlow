# Release process

Run this process directly on the base checkout. A release ships previously merged work and does not create a TaskFlow task or a `todo.md` item. The release owner approves the exact release commit before an annotated tag is created, a ref is pushed, or a GitHub Release is published.

After the user's explicit release request, register session-scoped release preparation as described in `hooks/README.md`; do not ask the user to authorize its file edits again. The registration does not replace exact-commit approval.

## Prepare the release

1. Verify the target repository and branch, synchronize the base by fast-forward, and start with a clean checkout. Confirm the changes are merged and the Hooks workflow passed on that base. Read the release routes in `TaskFlowDocs/repository-docs/index.md`, including the applicable contribution and style rules.
2. Write the version and date, user-visible changes, migration or installation impact, limitations, and verified results in the new `CHANGELOG.md` section. Link the green base CI run and state that the release diff consists of metadata and the generated Copilot runtime.
3. Run `bash hooks/release-version X.Y.Z`. It derives the manifest versions, both kinds of README samples (installed versions and fixed-version installation commands), and both marketplace refs from that single version. It leaves the changelog to the author and does not tag or push.
4. Generate the Copilot runtime from the merged, committed shared hooks and skills. Stage the generated files under the dedicated plugin root; the Copilot marketplace installs that directory from the release tag, not from a GitHub Release asset. Run this on the clean release base after the version bump:

   Use Git trees to preserve script executable bits on Windows.

   ```bash
   copilot_tmp="$(mktemp -d)"
   bash tools/build-copilot "$copilot_tmp/taskflow" &&
     git rm -r --ignore-unmatch -- .copilot-plugin/hooks .copilot-plugin/skills &&
     git read-tree --prefix=.copilot-plugin/hooks/ -u HEAD:hooks &&
     git read-tree --prefix=.copilot-plugin/skills/ -u HEAD:skills &&
     diff -r "$copilot_tmp/taskflow" .copilot-plugin &&
     rm -r -- "$copilot_tmp"
   ```

5. Run the local checks below. Commit the changelog, manifest and README changes, catalog ref updates, and generated Copilot runtime together on the base. Use the two subtree checks below on that commit before requesting approval. Send the exact commit and verification results to the release owner for approval.

```bash
bash hooks/repository-check .
bash hooks/release-check --prepare .
python3 <skill-creator>/scripts/quick_validate.py skills/taskflow
git diff --check
```

The release check compares the four manifests, newest changelog version, every README version sample, and both marketplace refs. The preparation mode requires a new tag name and ref-only catalogs. The default mode verifies the actual tagged catalogs and manifests. It also validates existing SHA pins on historical releases that already use them. A mismatch exits `2`. Missing manifest files exit `3`.

The local checks inspect release metadata and the Skill. The three-platform Hooks matrix on the merged base covers the implementation. Re-run a local smoke test when the release actually changes a surface it exercises. Record skipped and unavailable checks explicitly. Real host installation and runtime coverage are recorded separately from catalog validation.

## Publish the approved commit

All three marketplace catalogs and the plugin files live in the same release commit. Claude/Codex and CodeBuddy use `"ref": "vX.Y.Z"`; those catalogs on `main` continue pointing to the latest stable release. The Copilot catalog instead uses a relative path to the packaged plugin in the tag selected when adding the marketplace.

Follow `CONTRIBUTING.md` for the bookkeeping that belongs to no development task. The release owner must be able to push the target branch and tag together.

1. Verify `HEAD` still equals the approved release commit. Confirm remote `main` is the expected base and neither `refs/tags/vX.Y.Z` nor `refs/heads/vX.Y.Z` exists on the target remote. Stop on an existing ref, an inconclusive remote check, or a Copilot subtree mismatch:

   ```bash
   test "$(git rev-parse HEAD:hooks)" = "$(git rev-parse HEAD:.copilot-plugin/hooks)"
   test "$(git rev-parse HEAD:skills)" = "$(git rev-parse HEAD:.copilot-plugin/skills)"
   ```
2. Create an annotated tag named `vX.Y.Z` with subject `TaskFlow X.Y.Z`, verify it resolves to the approved commit, and run the release check in its default mode.

   ```bash
   git tag -a vX.Y.Z -m "TaskFlow X.Y.Z"
   git rev-parse 'refs/tags/vX.Y.Z^{commit}'
   bash hooks/release-check .
   ```

3. Push the branch and tag atomically. Stop if the push is rejected. Use a normal push so an existing version cannot be replaced.

   ```bash
   git push --atomic origin main:refs/heads/main refs/tags/vX.Y.Z:refs/tags/vX.Y.Z
   ```

4. Verify the live tag and branch resolve to the approved release commit. Run `bash tools/build-gemini-release <new-output-directory>` and attach the three resulting platform archives when publishing the GitHub Release from the existing tag with title `TaskFlow X.Y.Z`. The output directory must not exist. Give the assets the display labels `TaskFlow for Gemini - Windows`, `TaskFlow for Gemini - Linux`, and `TaskFlow for Gemini - macOS` respectively (using `file#label` with `gh release create`), without renaming the files. Open the English release notes with `TaskFlow X.Y.Z — YYYY-MM-DD` and include the release commit, tag, checks and install impact.
5. Read back the GitHub Release, verify `releases/latest` and all three catalogs at the tag, and verify the resulting main CI run.

The manifests are `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.codebuddy-plugin/plugin.json`, `.gemini-plugin/gemini-extension.json`, `.copilot-plugin/plugin.json`, and `package.json`. The marketplace files are `.claude-plugin/marketplace.json`, `.codebuddy-plugin/marketplace.json`, and `.github/plugin/marketplace.json`. Trae uses its hook configuration and the Skill from the selected checkout.

## Rollback

Prefer a corrective patch release and record the affected version and users. Moving or deleting a published tag requires explicit release-owner approval and a documented reason. Do not rewrite shared branch history. A correction to the default marketplace on `main` does not rewrite the snapshot at a published tag.

## Known limitations

- A generic plugin validator may reject the existing Codex manifest hook field even when the host and smoke tests accept it. Record the validator result and keep the hook declaration.
- Repository and release checks do not write Git refs or publish GitHub Releases.
- Package registries and signing are outside this release process.
