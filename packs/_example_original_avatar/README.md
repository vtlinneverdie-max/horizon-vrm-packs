# Track A Example: Original Full Avatar Pack / 軌道 A 範例：原創完整角色包

This folder is a **template example** for **Track A (`packs/`)** — redistributable original, CC0, or CC-BY avatar packs. No `.vrm` file is included in this example folder.

本資料夾為 **軌道 A（`packs/`）** 完整原創／CC0／CC-BY 角色包的範本（範例內不含實體 `.vrm` 檔）。

## How to Use / 如何複製與修改

1. Copy this folder to `packs/<your_pack_id>/` (remove the `_example_` prefix).
2. Place your redistributable `.vrm` model (e.g. `avatar.vrm`), `preview.png`, and optional `animations/*.vrma` inside the folder.
3. Update `pack.json` with your real `id`, `name`, `author`, `license`, `source_url`, and tuning values.
4. Run `python scripts/validate_packs.py` from the repository root to verify your `pack.json` and embedded VRM license header.

1. 複製本資料夾至 `packs/<your_pack_id>/`（請移除 `_example_` 前綴）。
2. 放入具備合法二次分發授權的 `.vrm` 模型檔（例如 `avatar.vrm`）、預覽圖 `preview.png` 與選用的 `animations/*.vrma`。
3. 修改 `pack.json` 中的 `id`、`name`、`author`、`license`、`source_url` 與各項縮放／物理參數。
4. 於倉庫根目錄執行 `python scripts/validate_packs.py`，確認 `pack.json` 與 `.vrm` 內建授權標頭皆通過檢查。
