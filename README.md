# Horizon VRM Community Packs / Horizon VRM 社群角色與動作包索引庫

Official community repository template for **`horizon-vrm-avatar`** avatar packs, configuration patches, and shared `.vrma` animation packs.

本倉庫為 **`horizon-vrm-avatar`** 的官方社群角色包、設定補丁包與通用 `.vrma` 動作包索引庫。

---

## Repository Structure / 目錄架構與三種投稿軌道

| Directory / 目錄 | Track / 軌道 | Contents / 收錄內容 | Allowed `.vrm`/`.glb`? / 是否允許模型檔？ |
| --- | --- | --- | --- |
| [`packs/`](packs/) | **Track A（完整角色包）** | Redistributable original, CC0, or CC-BY avatar packs (including `.vrm`, `pack.json`, `preview.png`, optional `.vrma`).<br>允許二次分發的原創／CC0／CC-BY 完整角色包（含 `.vrm`、`pack.json`、`preview.png` 與選用 `.vrma`）。 | Yes / 允許（須具備明確二次分發授權） |
| [`configs/`](configs/) | **Track B（純設定與商店導流包）** | Config-only tuning patches (`pack.json`, preview, optional `.vrma`, and official download/store link) for fan-made or paid models that forbid redistribution.<br>不含 `.vrm` 的純設定／調參補丁包，適用於禁止二次分發的二創模型，或導向 Booth / Gumroad / Ko-fi 的付費模型（內附原作者下載連結）。 | **No / 嚴禁** |
| [`animations/`](animations/) | **Track C（通用動作包）** | Redistributable global `.vrma` animation packs shared across standalone `.vrm` avatars.<br>可合法再分發的通用 `.vrma` 動作包，供所有單檔 `.vrm` 共用。 | **No / 嚴禁** |

---

## How to Install / 玩家安裝方式

### 1. Track A — Full Avatar Packs (`packs/`) / 完整角色包
1. Download the desired pack folder from `packs/<pack_id>/`.
2. In-game, press **`Y`** to open the VRM Avatar Menu, then **drag and drop the folder directly into the menu** (or copy it into your `vrm-avatars/` directory).

1. 從 `packs/<pack_id>/` 下載想要的角色包資料夾。
2. 進入遊戲後按下 **`Y`** 鍵開啟角色選單，**直接將整個資料夾拖進遊戲內角色選單即可匯入**（或手動複製到 `vrm-avatars/` 目錄）。

### 2. Track B — Config-Only Packs (`configs/`) / 純設定補丁包
1. Open the pack's `README.md` or `pack.json` and download/purchase the `.vrm` model from the original creator's `model_download_url` or `store_url`.
2. Place the downloaded `.vrm` file inside the config pack folder (matching the filename specified in `pack.json`, or leave a single `.vrm` in the folder).
3. Press **`Y`** in-game and **drag and drop the folder into the VRM Avatar Menu** to import.

1. 打開該設定包的 `README.md` 或 `pack.json`，透過 `model_download_url` 或 `store_url` 前往原作者頁面下載或購買 `.vrm` 模型。
2. 將下載好的 `.vrm` 放進該設定包資料夾中（檔名對應 `pack.json` 的 `model` 欄位，或資料夾內僅放單一 `.vrm`）。
3. 進入遊戲按 **`Y`** 鍵，**直接將資料夾拖進角色選單即可匯入**。

### 3. Track C — Global Animation Packs (`animations/`) / 通用 `.vrma` 動作包
1. Download the desired folder from `animations/<pack_id>/`.
2. Copy the folder into your `vrm-animations/` directory (or drag and drop if supported by your Mod version) so all standalone `.vrm` models can share those `.vrma` clips.

1. 從 `animations/<pack_id>/` 下載想要的動作包資料夾。
2. 將資料夾放入遊戲目錄下的 `vrm-animations/` 即可讓所有單檔 `.vrm` 共用該動作包。

---

## Included Default Packs & Credits / 預設收錄與原作者授權標示

| Pack ID | Track | Author / 原作者 | License / 授權 | Source / 原始來源 |
| --- | --- | --- | --- | --- |
| [`vroid_vita_cc0`](packs/vroid_vita_cc0/) | Track A (`packs/`) | pixiv Inc. (VRoid Studio) | `CC0-1.0` | https://github.com/madjin/vrm-samples/blob/master/vroid/beta/Vita.vrm |
| [`vroid_hair_sample_male_cc0`](packs/vroid_hair_sample_male_cc0/) | Track A (`packs/`) | pixiv Inc. (VRoid Studio) | `CC0-1.0` | https://github.com/madjin/vrm-samples/blob/master/vroid/beta/HairSample_Male.vrm |
| [`vrm_seed_san`](packs/vrm_seed_san/) | Track A (`packs/`) | VirtualCast, Inc. | `VRM-Public-License-1.0` | https://github.com/vrm-c/vrm-specification/tree/master/samples/Seed-san |
| [`vrm_constraint_twist_sample`](packs/vrm_constraint_twist_sample/) | Track A (`packs/`) | pixiv Inc. | `VRM-Public-License-1.0` | https://github.com/vrm-c/vrm-specification/tree/master/samples/VRM1_Constraint_Twist_Sample |
| [`vrm_starter_anims`](animations/vrm_starter_anims/) | Track C (`animations/`) | TK256 & ZaberKo | `MIT` | https://github.com/tk256ailab/vrm-viewer & https://github.com/ZaberKo/vrm-studio |

---

## Contributing / 創作者投稿

Want to share your original avatar, tuning preset, or `.vrma` animations? Please read **[CONTRIBUTING.md](CONTRIBUTING.md)** before opening a Pull Request.

想分享你的原創角色、調參設定或 `.vrma` 動作包嗎？提交 Pull Request 前請務必詳閱 **[CONTRIBUTING.md](CONTRIBUTING.md)**。

Run the local validator before submitting / 提交前請先於本機執行檢查腳本：

```bash
python scripts/validate_packs.py
```

---

## Disclaimer, Copyright & DMCA / 免責聲明與版權移除管道

- **Public Repository Boundary / 公開倉庫審核邊界**：
  This public repository strictly hosts **SFW (Safe For Work / All-Ages)** content with verified redistribution rights (`packs/`, `animations/`) or metadata-only tuning configs (`configs/`). All Pull Requests undergo automated checks and manual maintainer review.
  本公開倉庫嚴格僅收錄**全齡向（SFW）**且具備合法再分發授權之內容（`packs/`、`animations/`），或不含模型檔的純設定補丁（`configs/`）。所有投稿皆須經過自動化驗證與維護者人工審核。
- **Local Private Use / 玩家本機私下使用責任**：
  Users are solely responsible for any `.vrm` / `.glb` / `.vrma` files they download and load locally on their own machines, and must comply with each model's original license and terms of use.
  玩家於本機私下匯入與使用的任何 `.vrm` / `.glb` / `.vrma` 模型與動作檔，皆由玩家自行確認並遵守原作者之授權條款，與本公開倉庫無涉。
- **DMCA & Takedown Requests / 版權移除聯絡管道**：
  If you are a rights holder and believe any file in this repository infringes your copyright or violates your redistribution terms, please open a **GitHub Issue** titled `[DMCA / Copyright Removal] <pack_id>` or contact the repository maintainer directly. Verified requests will be removed promptly.
  若您為權利人，認為本倉庫內有任何檔案侵害您的著作權或違反二次分發條款，請直接開啟標題為 `[DMCA / Copyright Removal] <pack_id>` 的 **GitHub Issue**，或聯繫本倉庫維護者，經確認後將立即下架移除。

---

## Support Development / 自願贊助支持

All core features of `horizon-vrm-avatar` and this community index are **free and open-source forever**. If you would like to voluntarily support ongoing development and maintenance:

`horizon-vrm-avatar` 與本社群索引庫的所有核心功能**永久免費且開源**。若您願意自願支持後續開發與維護，可透過以下連結贊助：

- Ko-fi: [https://ko-fi.com/vtlinneverdiemax](https://ko-fi.com/vtlinneverdiemax)
