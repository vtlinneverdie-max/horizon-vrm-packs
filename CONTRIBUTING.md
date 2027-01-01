# Contributing Guidelines / 投稿規範

Thank you for contributing to the `horizon-vrm-avatar` community pack repository! Please read these rules carefully so your Pull Request can be reviewed and merged smoothly.

感謝你為 `horizon-vrm-avatar` 社群角色與動作包倉庫做出貢獻！提交 Pull Request 前請詳閱以下規範，以利快速通過審核。

---

## 1. Three Submission Tracks / 三條投稿軌道

| Track / 軌道 | Directory / 目錄 | Allowed Files / 允許檔案 | Forbidden Files / 禁止檔案 |
| --- | --- | --- | --- |
| **Track A**<br>Full Avatar Pack / 完整角色包 | `packs/<pack_id>/` | `pack.json`, `README.md`, `.vrm` / `.glb` (with redistribution rights), preview image (`.png`/`.jpg`/`.jpeg`/`.webp`), optional `.vrma` clips | Executables (`.exe`, `.dll`, `.bat`, `.ps1`, `.sh`, etc.), files > 80 MB, non-redistributable models, NSFW content |
| **Track B**<br>Config-Only Patch / 純設定補丁包 | `configs/<pack_id>/` | `pack.json` (must include `model_download_url` or `store_url`), `README.md`, preview image, optional redistributable `.vrma` clips | **Any `.vrm` or `.glb` file** (strictly blocked), executables, files > 80 MB, NSFW content |
| **Track C**<br>Global Animation Pack / 通用動作包 | `animations/<pack_id>/` | `pack.json`, `README.md`, preview image, redistributable `.vrma` files | **Any `.vrm` or `.glb` file**, executables, files > 80 MB, non-redistributable animations |

> **Folder Naming / 資料夾命名規則**：Use lowercase letters, digits, underscores, or hyphens only (e.g. `my_original_avatar`, `fantasy-sword-anims`). Avoid spaces and special characters. Folders prefixed with `_example_` are reserved for repository examples.

---

## 2. Hard Rules (Immediate Rejection) / 紅線規則（直接退件）

1. **SFW Only (All-Ages) / 嚴禁任何 NSFW 內容**：
   No nudity, sexually explicit content, excessive exposure, or adult-oriented assets. Any NSFW submission will be rejected immediately.
   嚴禁任何裸露、過度暴露、色情或成人向內容（僅接受全齡向 SFW 內容）。
2. **No Unauthorized Redistribution / 嚴禁侵權二次分發**：
   Do **not** upload `.vrm` or `.glb` files unless the original author explicitly allows redistribution (e.g., CC0, CC-BY, MIT, or explicit written permission).
   Crediting the author is **not** enough if redistribution is forbidden — for such models, submit a **Track B (`configs/`)** config-only pack linking to the original download page instead.
   未經原作者明確允許「二次分發（Redistribution）」的模型檔嚴禁上傳。僅註明出處但原作者禁止再分發者，請改投軌道 B（`configs/`）純設定包。
3. **Paid Models & External Stores / 付費模型規範**：
   Never upload paid `.vrm` / `.glb` files here, and this repository does not handle any payments. Creators of paid models are welcome to submit a **Track B (`configs/`)** pack with `pack.json`, preview images, and `store_url` pointing to Booth, Gumroad, Ko-fi, etc.
   付費模型不可將模型檔上傳本倉庫，本倉庫亦不經手任何金流；創作者可投稿軌道 B（`configs/`），附上 `pack.json`、預覽圖與 Booth / Gumroad / Ko-fi 外部商店連結導流。

---

## 3. Two-Stage Review Process / 兩階段審核流程

1. **Stage 1 — Automated Screening (GitHub Actions) / 自動化初篩**：
   Every PR automatically runs `python scripts/validate_packs.py` to verify:
   - Folder structure, safe filenames, forbidden executables, and 80 MB file size limit.
   - `pack.json` UTF-8 validity, required fields, and numeric parameter ranges.
   - Track isolation (no `.vrm`/`.glb` inside `configs/` or `animations/`).
   - Embedded GLB/VRM license headers (VRM 0.x & VRM 1.0), blocking `allowRedistribution == false` and flagging adult-usage flags for maintainer review.
2. **Stage 2 — Maintainer Manual Review / 維護者人工終審**：
   After CI passes, a maintainer will inspect the license proof and perform a **360° in-game visual inspection** to verify there are no policy violations or severe clipping/broken assets before merging.

---

## 4. `pack.json` Field Reference / 完整欄位說明表

### A. Mod-Supported Core Fields (`horizon-vrm-avatar` `src/avatar_pack.rs`)

These fields are parsed directly by the Mod. Unknown community fields are safely ignored by the Mod parser.

以下欄位由 `horizon-vrm-avatar` 本體直接讀取（Mod 解析器會安全忽略未知的社群擴充欄位）：

| Field / 欄位 | Type / 型別 | Range / Default | Description / 說明 |
| --- | --- | --- | --- |
| `id` | `string` | Folder name | Pack identifier (Mod uses folder name as canonical `pack_id`). / 角色包 ID（載入時以資料夾名稱為準）。 |
| `name` | `string` | **Required (CI)** | Display name shown in the `K` menu. / 顯示於遊戲內角色選單的名稱。 |
| `author` | `string` | **Required (CI)** | Original model/pack creator name. / 原作者或製作者名稱。 |
| `license` | `string` | **Required (CI)** | License identifier (e.g. `CC0-1.0`, `CC-BY-4.0`, `MIT`, `Custom (Config Only)`). / 授權條款。 |
| `description` | `string` | Optional | Short description of the pack. / 簡短介紹。 |
| `model` | `string` | Optional | Relative path to `.vrm`/`.glb` inside the pack folder (e.g. `"avatar.vrm"`). / 模型檔相對路徑。 |
| `preview` | `string` | Optional | Relative path to preview image (defaults to `preview.png` / `preview.jpg`). / 預覽圖相對路徑。 |
| `animations_dir` | `string` | Optional | Relative path to `.vrma` directory (defaults to `"animations"` or pack root for Track C). / `.vrma` 動作資料夾相對路徑。 |
| `scale` | `number` | `0.1` – `10.0` | Overall avatar scale multiplier (Mod clamps to `0.1..=10.0`). / 整體縮放倍率。 |
| `head_scale` | `number` | `0.5` – `2.0` | Head scale multiplier (Mod clamps to `0.5..=2.0`). / 頭部縮放倍率。 |
| `spring_stiffness` | `number` | `0.0` – `3.0` | SpringBone stiffness multiplier (Mod clamps to `0.0..=3.0`). / 物理骨骼硬度倍率。 |
| `spring_drag` | `number` | `0.0` – `3.0` | SpringBone drag/damping multiplier (Mod clamps to `0.0..=3.0`). / 物理骨骼阻尼倍率。 |
| `spring_gravity` | `number` | `0.0` – `3.0` | SpringBone gravity multiplier (Mod clamps to `0.0..=3.0`). / 物理骨骼重力倍率。 |
| `spring_wind` | `number` | `0.0` – `3.0` | SpringBone wind multiplier (Mod clamps to `0.0..=3.0`). / 物理骨骼風力倍率。 |
| `animations` | `object` | Optional | Per-state animation override map (e.g. `cross_fade_sec`, `idle`, `walk`, `run`, set to `{ "clip": "...", "speed": 1.0, "auto_ground": true }` or `"procedural"`). / 動作覆寫設定。 |

### B. Community Repository Extended Metadata / 社群倉庫擴充中繼欄位

Used by CI validation, cataloging, and Track B attribution (safely ignored by the Mod):

供社群索引、CI 檢查與軌道 B 導流使用（Mod 解析器會自動安全忽略）：

| Field / 欄位 | Type / 型別 | Requirement / 必填規範 | Description / 說明 |
| --- | --- | --- | --- |
| `source_url` | `string` | **Required (All Tracks)** | Original creator page, repo, or license proof URL. / 原作者發布頁、專案頁或授權證明連結。 |
| `model_download_url` | `string` | **Track B: at least one of `model_download_url` or `store_url`** | Direct official page where players download the free `.vrm` model. / 免費模型的官方下載頁面連結。 |
| `store_url` | `string` | **Track B: at least one of `model_download_url` or `store_url`** | External store page (Booth / Gumroad / Ko-fi) for paid models. / 付費模型的外部商店連結。 |
| `tags` | `string[]` | Optional | Searchable keywords (e.g. `["original", "fantasy", "cc-by"]`). / 搜尋標籤陣列。 |

---

## 5. How to Submit a PR / 提交 PR 步驟

1. Fork this repository and create a new branch.
2. Copy the matching `_example_*` folder from `packs/`, `configs/`, or `animations/` and rename it to your unique `<pack_id>`.
3. Edit `pack.json`, `README.md`, and add your preview image / permitted assets.
4. Run `python scripts/validate_packs.py` locally and make sure there are zero `ERROR` items.
5. Open a Pull Request and complete every item in the PR template checklist.

1. Fork 本倉庫並建立新分支。
2. 依投稿軌道複製 `packs/`、`configs/` 或 `animations/` 內的 `_example_*` 範例資料夾並重新命名為你的 `<pack_id>`。
3. 編輯 `pack.json`、`README.md`，放入預覽圖與符合軌道規範的檔案。
4. 於本機執行 `python scripts/validate_packs.py`，確認沒有任何 `ERROR`。
5. 發起 Pull Request 並完整填寫 PR 範本中的核對清單。
