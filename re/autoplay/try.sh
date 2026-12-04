#!/bin/bash
# try.sh <route> <variant>...  : append each variant ("cmd|cmd|...") to a copy of the route and say
# which pass. For finding a way round moving or random dangers.
here=$(cd "$(dirname "$0")" && pwd)
base=$1; shift
tmp=$here/routes/zz_try.route
n=0
for v in "$@"; do
  n=$((n + 1))
  { grep -vE '^(quit|shot|state)' "$base"; echo "$v" | tr '|' '\n'; printf 'state\nquit\n'; } > "$tmp"
  out=$("$here/drive.sh" -q -s 100 "$tmp")
  echo "variant $n rc=$? $(echo "$out" | grep -m1 'drive: FAIL') $(echo "$out" | grep 'state: room' | tail -1)   [$v]"
done
rm -f "$tmp" "$here"/checkpoints/zz_try.*
