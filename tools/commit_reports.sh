#!/usr/bin/env bash
# Commit the given files (first arg = commit message, rest = paths) and push
# to the current branch, retrying with a rebase if the branch moved.
# Usage: tools/commit_reports.sh "message" file1 [file2 ...]
set -u
MSG="$1"; shift
BRANCH="${GITHUB_REF_NAME:-arena/ae3c70cc-zil}"

git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"

echo "== files =="
ls -lh "$@"
echo "== git status =="
git status --short

git add -- "$@"
if git diff --cached --quiet; then
  echo "Nothing to commit"
  exit 0
fi
git diff --cached --stat
git commit -m "$MSG" || exit 1

for attempt in 1 2 3; do
  echo "== push attempt $attempt to $BRANCH =="
  if git push origin "HEAD:${BRANCH}"; then
    echo "Pushed OK"
    exit 0
  fi
  echo "Push failed, rebasing on latest $BRANCH..."
  git pull --rebase origin "$BRANCH" || exit 1
  sleep 3
done
echo "ERROR: push failed after 3 attempts"
exit 1
