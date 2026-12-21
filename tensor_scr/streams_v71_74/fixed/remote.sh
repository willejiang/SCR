#!/bin/bash
set -uo pipefail
run() {
  sha256sum -c INPUTS.sha256 || return 2
  nvidia-smi -L
  OMP_NUM_THREADS=1 python checkwindow.py || return 3
  timeout 1950 python -u window.py
}
run 2>&1 | tee run.txt
echo "${PIPESTATUS[0]}" >EXIT_CODE.txt
shopt -s nullglob
files=(EXIT_CODE.txt run.txt artifacts/*.pt artifacts/*.json artifacts/*.npz)
sha256sum "${files[@]}" > REMOTE.sha256
tar czf /content/v74w-result.tar.gz REMOTE.sha256 "${files[@]}"
