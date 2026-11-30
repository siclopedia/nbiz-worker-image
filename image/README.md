# NBtool 用のワーカーイメージ（薄いカスタムイメージ）

## これは何か

NBtool が使うカスタムノード（ADtailer の Impact Pack、プリプロセッサの controlnet_aux）を、RunPod 側で使えるようにするためのコンテナイメージ。

形は「薄い」ものにする。**ノード本体はイメージに焼かない**。イメージに入れるのは、ノードの依存ライブラリ（Python のパッケージ）だけ。ノード本体は各メンバーのネットワーク・ボリュームの `custom_nodes/` に置き、ワーカーの起動時にリンクして使う。「必要なものだけ RunPod に置いて使う」という前提を守るための形。

土台はマニュアルと同じ公式イメージ（`runpod/worker-comfyui:5.10.0-base`）なので、ComfyUI と torch の版は今まで通りで、通常の生成の動きは変わらない。

## 仕組み

- `Dockerfile`：土台のイメージから、Impact Pack と controlnet_aux の `requirements.txt` にある依存ライブラリだけを入れる（`ultralytics` と `timm` は requirements に無いので別途入れる）。ノード本体はビルド時の動作確認のためだけに一時的に置いて、確認が終わったら消す。
- `link_volume_nodes.sh`：ワーカー起動時に、ボリューム直下の `custom_nodes.zip` があれば初回だけ `custom_nodes/` へ展開し、その中の各ノードを `/comfyui/custom_nodes` へリンクする。ComfyUI は起動時にこのフォルダを読むので、リンクされたノードが使える。
- `pack_nodes.bat`：メンバーの PC で `custom_nodes.zip` を作る。2つのノードを取ってきて1つの ZIP にまとめる。

## ビルドと公開

- 公開ビルド置き場の `.github/workflows/build-worker-image.yml` が、`image/` に変更があった時に GitHub Actions でビルドして GHCR（`ghcr.io/n-biz/runpod-gen-kit-worker:v1`）へ置く。
- **GHCR のパッケージは非公開のまま**（RunPod 側に読み取り用の認証情報を登録して引く）。

## メンバーがやること（マニュアルへ入れる手順の要点）

1. エンドポイントのコンテナイメージを `ghcr.io/n-biz/runpod-gen-kit-worker:v1` に変える（他の設定はそのまま）。
2. `pack_nodes.bat` を実行して `custom_nodes.zip` を作り、自分の Muse に頼んでネットワーク・ボリュームの直下へ `custom_nodes.zip` という名前でアップロードする（WAI のアップロードと同じ S3 の手順）。
3. ADtailer を使った初回の生成で、顔検出モデル（`face_yolov8m.pt`）が自動でボリュームの `models/ultralytics/` に入る。自動で入らなかった時は、自分の Muse に頼んで置く。

## 確認方法

- ADtailer にチェックを入れて生成し、エラーにならず顔が描き直されること。
- プリプロセッサ（OpenPose・Depth・Canny・Lineart）を選んで ControlNet 生成し、エラーにならないこと。

## 制限（分かっていること）

- 新しいノードを足す時、そのノードが新しい Python の依存ライブラリを要する場合は、このイメージの作り直しが要る。依存ライブラリがすでに入っているノード（Impact Pack・controlnet_aux）は、ボリュームに置くだけで足せる。
- イメージの版は `v1`。依存ライブラリを増やした時は `v2` へ上げる。
