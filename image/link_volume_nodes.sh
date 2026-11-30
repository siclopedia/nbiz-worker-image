#!/usr/bin/env bash
# Container start hook for the NBtool worker image.
# - custom_nodes.zip がボリュームの直下にあれば、初回だけ custom_nodes/ へ展開する
#   （展開後のフォルダはボリュームに残るので、2回目以降は展開しない）。
# - ボリュームの custom_nodes/ にある各ノードを /comfyui/custom_nodes へリンクする。
#   ComfyUI は起動時にこのフォルダを読むので、リンクされたノードが使えるようになる。
# 失敗してもワーカーの起動は止めない（ノードが無くても通常生成は動く）。
if [ -f /runpod-volume/custom_nodes.zip ] && [ ! -d /runpod-volume/custom_nodes/ComfyUI-Impact-Pack ]; then
  echo "nbiz-worker: custom_nodes.zip を展開します"
  mkdir -p /runpod-volume/custom_nodes
  python -m zipfile -e /runpod-volume/custom_nodes.zip /runpod-volume/custom_nodes/ || echo "nbiz-worker: custom_nodes.zip の展開に失敗しました" >&2
fi
if [ -d /runpod-volume/custom_nodes ]; then
  mkdir -p /comfyui/custom_nodes
  for d in /runpod-volume/custom_nodes/*/; do
    [ -d "$d" ] || continue
    name=$(basename "$d")
    if [ ! -e "/comfyui/custom_nodes/$name" ]; then
      ln -s "$d" "/comfyui/custom_nodes/$name" && echo "nbiz-worker: custom node をリンク: $name"
    fi
  done
fi
exec "$@"
