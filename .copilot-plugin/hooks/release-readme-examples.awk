# Read or rewrite just the version-pinned TaskFlow installation commands.
# Keep both release scripts on the same list of commands and version grammar.
BEGIN {
  tag = "v[0-9]+[.][0-9]+[.][0-9]+"
  repo = "https://github[.]com/hkwuks/TaskFlow[.]git"
  pattern["Claude Code"] = "^claude plugin marketplace add '" repo "#" tag "'$"
  pattern["Codex"] = "^codex plugin marketplace add hkwuks/TaskFlow --ref " tag "$"
  pattern["Git checkout"] = "^git clone --branch " tag " " repo " taskflow-" tag "$"
  pattern["CodeBuddy"] = "^codebuddy plugin marketplace add [.]/taskflow-" tag "$"
  pattern["dsh"] = "^package=\"[$][(]npm pack --ignore-scripts [.]/taskflow-" tag "[)]\"$"
}
{
  line = $0
  sub(/\r$/, "", line)
  for (name in pattern) {
    if (line !~ pattern[name]) continue
    seen[name]++
    expected = line
    gsub(tag, "v" release, expected)
    if (rewrite) gsub(tag, "v" release)
    else if (line != expected) {
      printf "%s:%d: %s installation example must use v%s\n", readme, FNR, name, release > "/dev/stderr"
      failed = 1
    }
    break
  }
  if (rewrite) print
}
END {
  for (name in pattern) {
    if (seen[name]) continue
    printf "%s: missing version-pinned %s installation example\n", readme, name > "/dev/stderr"
    failed = 1
  }
  exit failed
}
