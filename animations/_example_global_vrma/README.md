# Track C Example: Global `.vrma` Animation Pack / 軌道 C 範例：通用 `.vrma` 動作包

This folder is a **template example** for **Track C (`animations/`)** — redistributable `.vrma` animation packs that players place in `vrm-animations/` to share across all standalone `.vrm` avatars.

本資料夾為 **軌道 C（`animations/`）** 通用 `.vrma` 動作包的範本，玩家將資料夾放入 `vrm-animations/` 即可讓所有單檔 `.vrm` 模型共用動作。

> **Allowed Files / 允許檔案**：Only `pack.json`, `README.md`, preview images (`.png`/`.jpg`/`.jpeg`/`.webp`/`.gif`), and `.vrma` files are permitted in `animations/`. No `.vrm` or `.glb` models.

## How to Use / 如何複製與修改

1. Copy this folder to `animations/<your_pack_id>/` (remove the `_example_` prefix).
2. Add your redistributable `.vrma` files directly into the folder (or into an `animations/` subfolder and update `animations_dir` in `pack.json`).
3. Update `pack.json` with your `id`, `name`, `author`, `license`, and `source_url`.
4. Run `python scripts/validate_packs.py` to confirm everything passes.

1. 複製本資料夾至 `animations/<your_pack_id>/`（請移除 `_example_` 前綴）。
2. 將可合法再分發的 `.vrma` 動作檔放入資料夾根目錄（或放進 `animations/` 子目錄並更新 `pack.json` 的 `animations_dir`）。
3. 更新 `pack.json` 的 `id`、`name`、`author`、`license` 與 `source_url`。
4. 執行 `python scripts/validate_packs.py` 確認通過檢查。
