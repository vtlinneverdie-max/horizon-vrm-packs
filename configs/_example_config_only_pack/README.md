# Track B Example: Config-Only / Store Redirect Pack / 軌道 B 範例：純設定補丁與商店導流包

This folder is a **template example** for **Track B (`configs/`)** — tuning presets for fan-made models that forbid redistribution or paid models hosted on Booth / Gumroad / Ko-fi.

本資料夾為 **軌道 B（`configs/`）** 純設定補丁包的範本，適用於禁止二次分發的二創模型，或導向 Booth / Gumroad / Ko-fi 的付費模型。

> **Important / 重要規則**：Never place `.vrm` or `.glb` files inside `configs/`. CI will automatically reject any model file in this directory.
> 嚴禁在 `configs/` 內放入任何 `.vrm` 或 `.glb` 模型檔，自動化腳本會直接攔截退件。

## How to Use / 如何複製與修改

1. Copy this folder to `configs/<your_pack_id>/` (remove the `_example_` prefix).
2. Edit `pack.json` with your recommended `scale`, `head_scale`, `spring_*` parameters, and fill in `source_url` plus at least one of `model_download_url` or `store_url`.
3. Add a `preview.png` (optional) and update `README.md` with clear instructions telling players where to download/purchase the model.
4. Run `python scripts/validate_packs.py` to confirm everything passes.

1. 複製本資料夾至 `configs/<your_pack_id>/`（請移除 `_example_` 前綴）。
2. 修改 `pack.json` 的建議縮放與物理參數，並填入 `source_url` 以及 `model_download_url` 或 `store_url`（至少填寫其一）。
3. 視需求附上預覽圖 `preview.png`，並在 `README.md` 說明玩家下載模型後該放在資料夾內的哪個檔名。
4. 執行 `python scripts/validate_packs.py` 確認通過檢查。
