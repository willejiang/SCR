#!/bin/bash
set -uo pipefail
run() {
  sha256sum -c INPUTS.sha256 || return 2
  nvidia-smi -L
  pip install -q safetensors || return 4
  OMP_NUM_THREADS=1 python test.py || return 3
  timeout 1950 python -u run.py
}
run 2>&1 | tee run.txt
echo "${PIPESTATUS[0]}" >EXIT_CODE.txt
shopt -s nullglob
files=(EXIT_CODE.txt run.txt artifacts/*.pt artifacts/*.json artifacts/*.npz)
sha256sum "${files[@]}" > REMOTE.sha256
tar czf /content/v100-result.tar.gz REMOTE.sha256 "${files[@]}"
