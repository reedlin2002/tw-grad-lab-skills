# tw-grad-lab-skills

幫助學生尋找並深入了解**台灣研究所實驗室與教授**的 Claude Code Agent Skills。

本專案提供兩個可在 Claude Code 中直接用斜線指令呼叫的技能（skills）：

- **`/find-grad-labs`** — 依研究興趣、指導風格與地區偏好，探索合適的研究所實驗室，
  並產生一份附證據的 HTML 報告。
- **`/investigate-grad-lab`** — 針對特定教授或實驗室做深入調查，產生一份有憑有據的
  HTML 側寫。

> 這些是 **skills**，不是要你手動跑腳本的工具。安裝後，在 Claude Code 內輸入
> `/find-grad-labs` 就能用。

## 需求

- 已安裝 [Claude Code](https://claude.com/claude-code)。
- **不需要 Python** — 報告由 Claude 依技能說明直接產生。

## 安裝

先把這個 repo 抓下來：

```bash
git clone https://github.com/reedlin2002/tw-grad-lab-skills.git
```

Claude Code 會從兩個位置載入 skills，擇一放入即可。

### A. 全域安裝（個人，所有專案都能用）

放到你家目錄的 `~/.claude/skills/`：

**macOS / Linux**

```bash
mkdir -p ~/.claude/skills
cp -r tw-grad-lab-skills/skills/find-grad-labs       ~/.claude/skills/
cp -r tw-grad-lab-skills/skills/investigate-grad-lab ~/.claude/skills/
```

**Windows (PowerShell)**

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse tw-grad-lab-skills\skills\find-grad-labs       "$HOME\.claude\skills\"
Copy-Item -Recurse tw-grad-lab-skills\skills\investigate-grad-lab "$HOME\.claude\skills\"
```

### B. 專案安裝（只在單一專案內可用）

改放到該專案的 `.claude/skills/`：

```bash
mkdir -p your-project/.claude/skills
cp -r tw-grad-lab-skills/skills/find-grad-labs       your-project/.claude/skills/
cp -r tw-grad-lab-skills/skills/investigate-grad-lab your-project/.claude/skills/
```

每個技能就是一個含 `SKILL.md` 的資料夾，安裝後路徑會長這樣：
`~/.claude/skills/find-grad-labs/SKILL.md`。

## 使用

在 Claude Code 中直接輸入斜線指令：

```
/find-grad-labs
/investigate-grad-lab
```

`/find-grad-labs` 會先問你研究領域、**就讀學校與成績**、地區、指導風格等問題，
接著搜尋並比較實驗室，最後產生一份 HTML 報告並自動開啟。

> 這兩個技能都設了 `disable-model-invocation: true`，代表**只會在你明確輸入指令時執行**，
> 不會被自動觸發。

## 專案結構

```
skills/
  find-grad-labs/          # /find-grad-labs 技能
    SKILL.md               #   主要說明與流程
    HTML-REPORT.md         #   報告結構
    EVIDENCE-RULES.md      #   證據與來源規範
  investigate-grad-lab/    # /investigate-grad-lab 技能
    SKILL.md
    HTML-REPORT.md
    EVIDENCE-RULES.md
docs/                      # 產品原則與來源政策
```

> 備註：`scripts/` 內的 Python 檔案是早期版本的報告產生器，**安裝與使用技能都不需要**，
> 可忽略（未來可能移除）。
