#!/bin/bash
set -euo pipefail
export PATH="$HOME/.local/bin:$PATH"
s="${1:?session id}"
sha256sum -c INPUTS.sha256
mkdir "$s"
tar czf "$s/input.tar.gz" INPUTS.sha256 go.py reader.py net.py back.py run.py test.py data.json make.py D19101.pt C9101.pt PROTOCOL.md launch.sh remote.sh
colab usage
colab sessions
colab new --gpu T4 -s "$s"
cleanup() {
    if ! timeout -k 3 30 colab stop -s "$s"; then
        timeout -k 3 25 "$HOME/.local/share/uv/tools/google-colab-cli/bin/python" -c '
import sys
from colab_cli.common import state
name = sys.argv[1]
session = state.get_session(name, ignore_missing_session=True)
if session:
    state.client.unassign(session.endpoint)
    state.store.remove(name)
' "$s"
    fi
    colab usage
    colab sessions
}
trap cleanup EXIT
colab usage
colab upload -s "$s" "$s/input.tar.gz" /content/v100-input.tar.gz
if ! echo '!mkdir -p /content/v100 && cd /content/v100 && tar xzf /content/v100-input.tar.gz && bash remote.sh' | timeout -k 3 1150 colab exec -s "$s" --timeout 1100; then
    echo 'Checking remote after disconnect'
    echo '!ls -lh /content/v100-result.tar.gz; tail /content/v100/run.txt' | timeout -k 2 90 colab exec -s "$s" --timeout 80 || true
fi
for attempt in 1 2 3; do
  if colab download -s "$s" /content/v100-result.tar.gz "$s/result.tar.gz" && gzip -t "$s/result.tar.gz"; then break; fi
  sleep 5
done
if ! gzip -t "$s/result.tar.gz" 2>/dev/null; then echo "!cd /content/v100 && tar czf /content/backup.tar.gz REMOTE.sha256 run.txt EXIT_CODE.txt artifacts" | colab exec -s "$s" --timeout 120; colab download -s "$s" /content/backup.tar.gz "$s/result.tar.gz"; fi
tar xzf "$s/result.tar.gz" -C "$s"
(cd "$s" && sha256sum -c REMOTE.sha256 --quiet)
test "$(cat "$s/EXIT_CODE.txt")" = 0
