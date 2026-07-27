# tw-grad-lab-skills

> **一點小小的心路歷程**
>
> 我自己也在準備研究所，找實驗室的時候常常覺得資訊很散：教授的研究方向、實驗室的風氣、
> 到底適不適合我，都得東翻西找。所以我做了這套 skills，想用比較有系統的方式，
> 快速找到**「可能」**適合我的教授與實驗室——它不是幫我做決定，而是幫我少走一點冤枉路、
> 先把候選名單整理清楚；剩下的，還是要自己去寫信、去面談確認。
> 如果你也正在找研究所，希望它對你也有幫助 🙌

幫助學生尋找並深入了解**台灣研究所實驗室與教授**的 Agent Skills，
可在 Claude Code、Codex 等支援 Agent Skills 的工具中使用。

## 技能介紹

這個 repo 收錄兩個技能，通常搭配使用——先用 `find-grad-labs` 找出候選名單，
再用 `investigate-grad-lab` 深入了解你最在意的那幾位教授：

### 🔎 `/find-grad-labs` — 探索合適的實驗室

先問你研究領域、**就讀學校與成績**、地區、指導風格與生涯目標，接著跨校搜尋並比較實驗室，
最後產生一份 HTML 報告，內容包含候選教授卡片、比較矩陣、學生風評（社群風評，標示未經查證）、
reach / match / safety 落點參考，以及可點擊的來源清單。

### 🔬 `/investigate-grad-lab` — 深入調查單一教授 / 實驗室

給它一位特定教授或實驗室，它會以官方與學術來源做深入調查，產生一份有憑有據的 HTML 側寫：
研究方向、近期重點、與你的契合點、待確認事項與後續可以提問的問題。

## 需求

- [Node.js](https://nodejs.org/)（安裝時會用到 `npx`）。
- 任一支援 Agent Skills 的 coding agent，例如 [Claude Code](https://claude.com/claude-code)
  或 Codex（`skills` CLI 支援 70+ 種 agent）。
- **不需要 Python** — 報告由 agent 依技能說明直接產生。

## 安裝

用 [`skills`](https://github.com/vercel-labs/skills) CLI 安裝，過程會問你要裝哪些技能、
裝到哪個 agent：

```bash
# 一鍵安裝
npx skills add reedlin2002/tw-grad-lab-skills

# 先列出這個 repo 有哪些技能
npx skills add reedlin2002/tw-grad-lab-skills --list

# 只裝其中一個
npx skills add reedlin2002/tw-grad-lab-skills --skill find-grad-labs
npx skills add reedlin2002/tw-grad-lab-skills --skill investigate-grad-lab
```

### 管理已安裝的技能

```bash
npx skills list      # 列出已安裝的技能
npx skills update    # 更新到最新版
npx skills remove    # 移除技能
```

### 手動安裝（備援）

不想用 CLI，也可以把技能資料夾直接複製到 agent 的 skills 目錄。以 Claude Code 為例，
全域放 `~/.claude/skills/`、單一專案放 `<專案>/.claude/skills/`：

```bash
git clone https://github.com/reedlin2002/tw-grad-lab-skills.git
cp -r tw-grad-lab-skills/skills/find-grad-labs       ~/.claude/skills/
cp -r tw-grad-lab-skills/skills/investigate-grad-lab ~/.claude/skills/
```

Windows（PowerShell）：

```powershell
git clone https://github.com/reedlin2002/tw-grad-lab-skills.git
Copy-Item -Recurse tw-grad-lab-skills\skills\find-grad-labs       "$HOME\.claude\skills\"
Copy-Item -Recurse tw-grad-lab-skills\skills\investigate-grad-lab "$HOME\.claude\skills\"
```

## 使用

### 在 Claude Code

安裝後直接輸入斜線指令：

```
/find-grad-labs
/investigate-grad-lab
```

### 在 Codex

安裝時選 Codex，或直接指定 `--agent codex`；在 Codex 中改用 `$` 呼叫（或用 `/skills` 選單）：

```bash
npx skills add reedlin2002/tw-grad-lab-skills --agent codex
```

```
$find-grad-labs
$investigate-grad-lab
```

> **只在你明確呼叫時執行。** 兩個技能都設了 Claude 的 `disable-model-invocation: true`；
> 由於 Codex 不吃這個設定，另外附了 `agents/openai.yaml`
> （`policy.allow_implicit_invocation: false`）作為對應，確保在 Codex 也不會被自動觸發。

## 專案結構

```
skills/
  find-grad-labs/          # /find-grad-labs 技能
    SKILL.md               #   主要說明與流程
    HTML-REPORT.md         #   報告結構
    EVIDENCE-RULES.md      #   證據與來源規範
    agents/openai.yaml     #   Codex 設定（維持手動呼叫）
  investigate-grad-lab/    # /investigate-grad-lab 技能
    SKILL.md
    HTML-REPORT.md
    EVIDENCE-RULES.md
    agents/openai.yaml
docs/                      # 產品原則與來源政策
```

每個技能都是一個含 `SKILL.md`（YAML frontmatter 具備 `name`、`description`）的資料夾，
符合 Agent Skills 標準，因此可被 `skills` CLI 自動安裝。
