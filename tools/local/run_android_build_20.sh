#!/usr/bin/env bash
# Diagnostic capture only: preserve the build's status and original output.
set -uo pipefail
diagnostics="${READER_ANDROID_DIAGNOSTICS_DIR:-$PWD/android-build-diagnostics}"
seconds="${ANDROID_BUILD_TIMEOUT_SECONDS:-2100}"
if [[ ! "$seconds" =~ ^[1-9][0-9]*$ ]]; then
  echo 'ANDROID_BUILD_TIMEOUT_SECONDS must be a positive integer' >&2
  exit 2
fi
mkdir -p "$diagnostics" || exit 2
commit=$(git rev-parse HEAD) || exit 2
printf '%s\n' "$commit" > "$diagnostics/source-commit.txt"
printf '%s\n' 'npm run tauri -- android build --debug --apk --target aarch64 --ci' > "$diagnostics/command.txt"
monitor() {
  while true; do
    {
      date -u '+%Y-%m-%dT%H:%M:%SZ'
      cat /proc/loadavg
      cat /proc/meminfo
      df -Pk .
      ps -eo pid,ppid,rss,pcpu,comm --sort=-rss | head -16
    } >> "$diagnostics/resources.log" 2>&1
    sleep 30
  done
}
monitor </dev/null >/dev/null 2>&1 &
monitor_pid=$!
cleanup() { kill "$monitor_pid" 2>/dev/null || true; wait "$monitor_pid" 2>/dev/null || true; }
trap cleanup EXIT
TIMEFORMAT='build timing: real=%R user=%U sys=%S seconds'
{ time timeout --signal=TERM --kill-after=30s "${seconds}s" \
  npm run tauri -- android build --debug --apk --target aarch64 --ci; } \
  2>&1 | tee "$diagnostics/build.log"
statuses=("${PIPESTATUS[@]}")
build_status=${statuses[0]}
tee_status=${statuses[1]}
printf '{"build_exit_code":%s,"tee_exit_code":%s,"timeout_seconds":%s}\n' \
  "$build_status" "$tee_status" "$seconds" > "$diagnostics/result.json"
if (( build_status != 0 )); then exit "$build_status"; fi
exit "$tee_status"
