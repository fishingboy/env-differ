# env-differ

比較兩個 `.env` 檔案差異的命令列工具。

- 自動忽略註解（`#` 開頭）與空行
- 按鍵名字母排序後比較
- 清楚標示新增、移除與變更的設定值

## 需求

Python 3.9+，不需安裝額外套件。

## 安裝

從 GitHub 安裝：

```bash
pip install git+https://github.com/fishingboy/env-differ.git
```

或 clone 後本地安裝（開發模式）：

```bash
git clone git@github.com:fishingboy/env-differ.git
cd env-differ
pip install -e .
```

安裝後即可使用 `env-differ` 命令。

## 使用方式

```bash
env-differ <left.env> <right.env> [--same]
```

或直接執行腳本：

```bash
python env_differ.py <left.env> <right.env> [--same]
```

### 選項

| 選項     | 說明                         |
|----------|------------------------------|
| `--help` | 顯示使用說明                 |
| `--same` | 一併顯示兩邊相同的設定值     |

## 範例

**left.env**
```
# Database
DB_HOST=localhost
DB_PORT=5432
APP_ENV=development
ONLY_IN_LEFT=true
```

**right.env**
```
# Database
DB_HOST=localhost
DB_PORT=5433
APP_ENV=production
ONLY_IN_RIGHT=true
```

```bash
$ env-differ left.env right.env
Changed:
  APP_ENV: development -> production
  DB_PORT: 5432 -> 5433
Only in right file:
  + ONLY_IN_RIGHT=true
Only in left file:
  - ONLY_IN_LEFT=true
```

加上 `--same` 顯示相同的設定：

```bash
$ env-differ left.env right.env --same
Changed:
  APP_ENV: development -> production
  DB_PORT: 5432 -> 5433
Only in right file:
  + ONLY_IN_RIGHT=true
Only in left file:
  - ONLY_IN_LEFT=true
Same:
  = DB_HOST=localhost
```

兩檔完全相同時：

```bash
$ env-differ left.env left.env
✓ No differences found.
```

## 輸出格式說明

| 前綴 | 意義                   |
|------|------------------------|
| 無   | 值有變更，顯示 `舊值 -> 新值` |
| `+`  | 僅存在於右側檔案       |
| `-`  | 僅存在於左側檔案       |
| `=`  | 兩側值相同（需 `--same`）|
