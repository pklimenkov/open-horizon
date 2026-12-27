#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
curl -fLsS --retry 3 https://github.com/ggml-org/llama.cpp/releases/download/b13733/llama-b13733-bin-ubuntu-x64.tar.gz -o "$tmp/runtime.tar.gz"
echo "c802158d8e14a35c5ea9283627ffef40bcbcb52e5bb67a0584050f3eaa81877e  $tmp/runtime.tar.gz" | sha256sum -c -
tar -xzf "$tmp/runtime.tar.gz" -C "$tmp"
curl -fLsS --retry 3 https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/91cad51170dc346986eccefdc2dd33a9da36ead9/qwen2.5-1.5b-instruct-q4_k_m.gguf -o "$tmp/model.gguf"
echo "6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e  $tmp/model.gguf" | sha256sum -c -
bin=$(find "$tmp" -name llama-server -type f -print -quit)
LD_LIBRARY_PATH=$(dirname "$bin") "$bin" -m "$tmp/model.gguf" --host 127.0.0.1 --port 8089 -c 8192 -np 1 -t 4 > "$tmp/model.log" 2>&1 &
pid=$!
trap 'kill "$pid" || true' EXIT
for i in {1..90}; do
  if curl -sf http://127.0.0.1:8089/health; then node "${2:-play.mjs}" "$1"; exit 0; fi
  kill -0 "$pid" || break
  sleep 1
done
tail -30 "$tmp/model.log"
exit 1
