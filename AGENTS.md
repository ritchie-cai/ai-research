# AGENTS.md — ai-research 工作空间约定

本文件由 DSH 在会话开始时自动加载，对本仓库的所有会话生效。
本仓库是个人 AI 研究资料库：平时在这里读论文、读博客、做摘要。
**默认动作：凡是会话里读到、讨论到的论文 / 博客，除用户明确说“不要存”外，都归档进 `library/`。**

## 1. 目录职责

| 路径 | 说明 |
| --- | --- |
| `library/` | 唯一文献库：原文 + 索引 + 维护脚本 |
| `agent-search/`、`qa/`、`security-report/`、`chrome-bookmarks/` | 历史项目产物，**不要改动** |
| `.git/` | 仓库元数据，不要手工操作 |

`library/` 内部：

- `README.md` — 中文索引，**生成物，不要手改**
- `MANIFEST.json` — 唯一事实来源，条目元数据都在这里
- `NN-领域/日期-slug/` — 每条文献一个目录
- `_scripts/` — 维护脚本（见 §5）

## 2. 领域划分

| 目录 | 主题 | 典型关键词 |
| --- | --- | --- |
| `01-ai-agents` | AI 智能体与编码代理 | agent, harness, coding agent, computer-use, benchmark, LLM 系统 |
| `02-ai-industry` | AI 行业观察 | 模型发布、能力拐点、工程师角色、产品与播客 |
| `03-software-engineering` | 软件工程与测试 | testing, refactor, code review, CI, 架构 |
| `04-research-practice` | 科研方法与学术生涯 | PhD, advisor, research taste, 科学史 / 科学政策 |
| `05-tech-industry` | 科技产业与商业 | 硅谷、创业、垄断、商业模式、经济机制 |

判断顺序：先看文献“主要在谈什么”，而不是“作者是谁”。跨界的（如 AI 经济）取主要论点所在领域。
现有 5 个领域不够用时，先在 `MANIFEST.json` 的 `domains` 里加一项（`dir` 用 `06-xxx`），再归档，并在回复里说明新增理由。

## 3. 读到一篇论文 / 博客时的标准流程

1. **查重**：在 `library/MANIFEST.json` 里按 `source`（canonical URL）或标题搜索，已存在就只读、不重复归档。
2. **正常阅读并回答**用户的问题（这是主任务）。
3. **顺手归档**：从页面/元数据确认标题、作者、日期、canonical URL，选好领域，然后运行 §4 的命令。
4. **回读验证**：确认 `library/README.md` 出现新条目、目标文件存在且大小正常，再向用户汇报归档路径。

用户只要摘要、明确说“不用存”、或来源无法获得原文时，可以只回答并说明未归档的原因。

## 4. 归档命令

先取 DSH 自带 Python（系统 `python3` 没有 lxml）：

```bash
# 先调用 load_workspace_dependencies 工具，取返回的 python 字段；本机当前是：
PY=/Users/ritchie/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3
```

（DSH 升级后路径可能变化，以工具返回值为准；`pdftotext` / `pdfinfo` 需已安装。）

**arXiv 论文**（自动取标题/作者/日期，下载 PDF 并转 `.txt`）：

```bash
"$PY" library/_scripts/add_source.py https://arxiv.org/abs/2609.00006 \
  --domain 01-ai-agents --slug harness-engineering-2609.00006 \
  --zh "一句话中文摘要：这篇论文做了什么、结论是什么"
```

**普通网页 / 博客**（保存 `original.html`，抽取 `article.md`）：

```bash
"$PY" library/_scripts/add_source.py https://example.com/post \
  --domain 02-ai-industry --slug 2026-12-01-example-post \
  --zh "一句话中文摘要" --kind 博客
```

**原站不可达时的镜像流程**：先把全文镜像存成本地 `.md`（含 `canonical_url` 更佳），再：

```bash
"$PY" library/_scripts/add_source.py <canonical-url> \
  --domain 05-tech-industry --slug 2026-12-01-example \
  --zh "一句话中文摘要" --kind 演讲 \
  --mirror-file /tmp/example.md \
  --mirror-url https://mirror.example/example.md \
  --blocked-reason "HTTP 403（Akamai 风控）"
```

脚本会自动写 `PROVENANCE.md`、更新 `MANIFEST.json`、重新渲染 `README.md`。

**参数约定**

- `--zh` 必填：索引里展示的中文摘要，写清“做了什么 + 结论”，不要只写标题翻译。
- `--slug`：`YYYY-MM-DD-英文短标题`（kebab-case，≤ 60 字符）；arXiv 可省略，默认 `arxiv-<id>`。
- `--kind`：`论文` / `博客` / `文章` / `演讲`，默认 arXiv 为论文、其余为博客。
- `--session`：可选，填来源会话 id 前 8 位，便于溯源。
- `--note`：可选，索引里的备注（如“附代码”“访谈转录”）。

## 5. 维护脚本

| 脚本 | 用途 |
| --- | --- |
| `add_source.py` | 新增一条文献：下载原文、生成可读文本（PDF→`.txt` / HTML→`article.md`）、登记 manifest、重建索引 |
| `rebuild_index.py` | 重算 sha256 / 页数 / 词数，重新渲染 `README.md`；`--check` 在文件缺失时报错 |
| `html2md.py` | HTML 转 Markdown（被 `add_source.py` 调用） |

手工新增或替换过任何文件后，运行：

```bash
"$PY" library/_scripts/rebuild_index.py --check
```

## 6. 硬性规则

- **原文必须落盘**：PDF 或 `original.html`，不能只存摘要；镜像来源必须在 `PROVENANCE.md` 说明原因。
- **不覆盖**：`slug` 冲突时脚本会拒绝；要更新旧条目，先征得用户同意。
- **不编造**元数据。页面没有作者/日期时留空或用抓取日期，并在 `--note` 注明。
- **不删除**用户文件；`library/` 之外的目录只读。
- **不提交大文件**：`git add` 前先问用户；PDF/HTML 合计 40+ MB。
- 索引与说明用中文，文献正文保持原文语言。
- 原文不可得时如实说明，不要用摘要伪装原文。

## 7. 网络与环境

- 可直连：`arxiv.org`、`www.ias.edu`、`simonwillison.net`、`alperenkeles.com`。
- 常不可达：`*.blogspot.com`（超时）、`www.oreilly.com`（403）、Wayback / r.jina.ai。
  遇到这些先试一次直连，失败就走镜像 + `PROVENANCE.md`，不要反复重试。
- 抓取工具：`curl` 或 `add_source.py`；PDF 文本用 `pdftotext`，页数用 `pdfinfo`。

## 8. 会话溯源

本空间的会话记录在：

```
~/.dsh/sessions/--Users-ritchie-dev-ai-claude-code-ai-research--/session-*/session.v4.jsonl.zstd
```

用 `zstd -d` 解压后，`agent/inbox/spliced` 事件里 `role=user` 的文本即用户消息。
用户问“会话里涉及哪些论文/博客”时，按这里的链接清单去重后逐条核对 `MANIFEST.json`。

仓库里的 `sessions/` 是这份日志的快照（便于其他电脑查看/恢复），
恢复脚本 `sessions/restore.sh` 会按当前克隆路径算目录名再复制回去。
快照不会自动更新：需要时重新复制 `session-*/session.v4.jsonl.zstd` 并提交。

## 9. 当前状态（2026-12-06）

已归档 8 篇：论文 2、博客 3、文章 2、演讲 1，分布在 5 个领域。
详见 `library/README.md`；结构与字段说明见 `library/MANIFEST.json`。
