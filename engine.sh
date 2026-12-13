#!/bin/bash
set -euo pipefail
cd "$RUNNER_TEMP"
get() {
  local name="$1" url="$2" checksum="$3"
  if ! echo "$checksum  $name" | sha256sum -c --status 2>/dev/null; then
    curl --fail --retry 3 --proto '=https' --proto-redir '=https' -sSL --max-time 460 "$url" -o "$name.part"
    echo "$checksum  $name.part" | sha256sum -c -
    mv "$name.part" "$name"
  fi
}
get qwen.gguf 'https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF/resolve/a06e946bb6b655725eafa393f4a9745d460374c9/Qwen3-4B-Instruct-2507-Q4_K_M.gguf' 3605803b982cb64aead44f6c1b2ae36e3acdb41d8e46c8a94c6533bc4c67e597
get llama.tgz 'https://github.com/ggml-org/llama.cpp/releases/download/b13171/llama-b13171-bin-ubuntu-x64.tar.gz' 9dfd06783e12d2d03db426fa77497f380acea847b8b3ce1c24b9d6b11b401e9b
mkdir -p engine
tar -xzf llama.tgz -C engine --strip-components=1
export LD_LIBRARY_PATH="$PWD/engine"
./engine/llama-server -m qwen.gguf --host 127.0.0.1 --port 8911 -c 4096 -np 1 -t 4 --no-webui >server.log 2>&1 &
llama=$!
trap 'kill "$llama" 2>/dev/null || true' EXIT
for i in {1..100}; do
  if ! kill -0 "$llama"; then tail -30 server.log; exit 1; fi
  if curl -sf http://127.0.0.1:8911/health >/dev/null; then break; fi
  sleep 1
done
curl -fsS http://127.0.0.1:8911/health
cd "$GITHUB_WORKSPACE"
python3 daily.py compose
