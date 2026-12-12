# 研究会话文献库

> 从本工作空间（`ai-research`）的历史会话中提取的 **26 篇论文与文章**，按 **5 个领域**归档：
> 每篇保留原文（PDF / 原始 HTML）与可检索的纯文本，并记录来源、日期与获取方式。
> 整理日期：2026-12-07

## 一览

| 领域 | 篇数 | 内容 |
| --- | ---: | --- |
| [AI 智能体与编码代理](01-ai-agents/) `01-ai-agents/` | 3 | 编码 agent、computer-use agent 的系统实现与评测基准。 |
| [AI 行业观察](02-ai-industry/) `02-ai-industry/` | 5 | 一线实践者对模型能力拐点、工程师角色变化的观察。 |
| [软件工程与测试](03-software-engineering/) `03-software-engineering/` | 2 | 测试方法论：分类词汇、性质测试与随机测试。 |
| [科研方法与学术生涯](04-research-practice/) `04-research-practice/` | 2 | 科研的长期主义：无用之用，以及 AI 时代如何做研究、带学生。 |
| [科技产业与商业](05-tech-industry/) `05-tech-industry/` | 14 | 硅谷的商业逻辑变迁，以及 AI 经济的机制设计。 |
| **合计** | **26** | 论文 2、博客 16、文章 7、演讲 1 |

## 目录结构

```
library/
├── 01-ai-agents/
│   ├── harness-engineering-2609.00006/
│   │   ├── 2609.00006.pdf
│   │   └── 2609.00006.txt
│   ├── os-omni-2611.34232/
│   │   ├── 2611.34232.pdf
│   │   └── 2611.34232.txt
│   └── 2026-11-06-components-of-agent-memory/
│       ├── article.md
│       └── original.html
├── 02-ai-industry/
│   ├── 2026-11-24-three-llm-inflection-points/
│   │   ├── article.md
│   │   └── original.html
│   ├── 2026-11-29-lennys-podcast-coding-is-solved/
│   │   ├── article.md
│   │   └── original.html
│   ├── 2026-11-24-artificial-monkey-mind/
│   │   ├── article.md
│   │   └── original.html
│   ├── 2026-11-01-llm-agents-serve-parent-companies/
│   │   ├── article.md
│   │   └── original.html
│   └── 2026-12-06-local-models-are-good-enough/
│       ├── article.md
│       └── original.html
├── 03-software-engineering/
│   ├── 2025-08-16-a-better-vocabulary-for-testing/
│   │   ├── article.md
│   │   └── original.html
│   └── 2026-12-06-llm-ui-smells/
│       ├── article.md
│       └── original.html
├── 04-research-practice/
│   ├── 2026-11-10-advice-for-young-researchers/
│   │   └── article.md
│   └── 1939-the-usefulness-of-useless-knowledge/
│       ├── UsefulnessHarpers.pdf
│       └── UsefulnessHarpers.txt
├── 05-tech-industry/
│   ├── 2026-11-20-what-happened-to-silicon-valley/
│   │   └── article.md
│   ├── 2014-08-26-esp8266-five-dollar-wifi-module/
│   │   ├── article.md
│   │   └── original.html
│   ├── 2021-03-18-nabu-casa-acquires-esphome/
│   │   ├── article.md
│   │   └── original.html
│   ├── 2024-04-22-espressif-acquires-m5stack/
│   │   ├── article.md
│   │   └── original.html
│   ├── 2024-05-13-espressif-developer-portal/
│   │   ├── article.md
│   │   └── original.html
│   ├── 2017-12-05-espressif-xiaomi-iot/
│   │   ├── article.md
│   │   └── original.html
│   ├── 2020-04-15-espressif-rainmaker/
│   │   ├── article.md
│   │   └── original.html
│   ├── 2022-07-05-espressif-matter-solution/
│   │   ├── article.md
│   │   └── original.html
│   ├── 2026-04-08-espressif-documentation-mcp/
│   │   ├── article.md
│   │   └── original.html
│   ├── 2026-11-27-esp-zerocode-ai/
│   │   ├── article.md
│   │   └── original.html
│   ├── 2024-11-08-esp-component-registry/
│   │   ├── article.md
│   │   └── original.html
│   ├── 2024-12-19-home-assistant-open-voice/
│   │   ├── article.md
│   │   └── original.html
│   ├── 2026-12-03-espressif-developer-ecosystem-customer-structure/
│   │   ├── article.md
│   │   └── original.html
│   └── 2026-12-06-arr-stands-for-fraud/
│       ├── article.md
│       └── original.html
├── README.md
├── MANIFEST.json
└── _scripts/                 # 维护脚本（见 AGENTS.md）
```

## 01 · AI 智能体与编码代理

编码 agent、computer-use agent 的系统实现与评测基准。

### Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents — A Source-Code Study of Eleven Systems

源码级解剖 11 个生产级编码 agent（Claude Code、Codex CLI、Gemini CLI、OpenHands、Aider 等）：7 大子系统、29 个复现模式；两个反直觉发现——几乎没人用通用 agent 框架，也没人用向量检索做代码检索。

- **类型**：论文　**作者**：Paul Barbaste, Tristan Darrigol, Germain Vu, Tom Wiltberger　**日期**：2026-07-15
- **篇幅**：83 页
- **原文**：<https://arxiv.org/abs/2609.00006>
- **本地**：01-ai-agents/harness-engineering-2609.00006/
  - [2609.00006.pdf](01-ai-agents/harness-engineering-2609.00006/2609.00006.pdf) — 941 KB
  - [2609.00006.txt](01-ai-agents/harness-engineering-2609.00006/2609.00006.txt) — 280 KB
- **备注**：arXiv 2609.00006v1（cs.SE）；PDF 标注 2026-07-15，arXiv 编号为 2026-09。

### OS-Omni: Benchmarking Generalist Computer-Using Agents on Long-Horizon Workflows Across Platforms

覆盖 Windows / Ubuntu / macOS / iOS / Android / Web 的长程 computer-use 基准：每平台 48 个任务 + 12 条跨平台流程；最强 agent 成功率 68.5%，仍落后人类 77.3%，iOS / macOS 差距超过 25 个百分点。

- **类型**：论文　**作者**：OS-Omni Team　**日期**：2026-11-25
- **篇幅**：77 页
- **原文**：<https://arxiv.org/abs/2611.34232>
- **本地**：01-ai-agents/os-omni-2611.34232/
  - [2611.34232.pdf](01-ai-agents/os-omni-2611.34232/2611.34232.pdf) — 39.6 MB
  - [2611.34232.txt](01-ai-agents/os-omni-2611.34232/2611.34232.txt) — 120 KB
- **备注**：arXiv 2611.34232v1（cs.CV）。

### The components of agent memory

Anthropic 提出 agent 记忆的四层结构（transcript 日志、记忆笔记、wiki 等记忆表示、预注入的 context）与「做梦」式离线整理：用 transcript 校正记忆、增量构建 wiki、回填会话遗漏。实验显示记忆让 CL-Bench 任务大幅提分，而放任模型自主判断重要性（而非预定规则）效果最好。

- **类型**：博客　**作者**：　**日期**：2026-11-06
- **篇幅**：约 4,858 词
- **原文**：<https://www.anthropic.com/research/components-of-agent-memory>
- **本地**：01-ai-agents/2026-11-06-components-of-agent-memory/
  - [article.md](01-ai-agents/2026-11-06-components-of-agent-memory/article.md) — 32 KB
  - [original.html](01-ai-agents/2026-11-06-components-of-agent-memory/original.html) — 245 KB

## 02 · AI 行业观察

一线实践者对模型能力拐点、工程师角色变化的观察。

### Three LLM inflection points in twelve months

过去 12 个月模型能力的三个拐点：Claude Opus 4.5（2025-11）让编码 agent 变得可靠、Fable 类模型（2026 年中）在推理与写作上跃升、3D 建模与游戏开发（2026 秋）开始被一次性生成。

- **类型**：博客　**作者**：Simon Willison　**日期**：2026-11-24
- **篇幅**：约 1,299 词
- **原文**：<https://simonwillison.net/2026/Nov/24/llm-inflection-points/>
- **本地**：02-ai-industry/2026-11-24-three-llm-inflection-points/
  - [article.md](02-ai-industry/2026-11-24-three-llm-inflection-points/article.md) — 9 KB
  - [original.html](02-ai-industry/2026-11-24-three-llm-inflection-points/original.html) — 25 KB
- **备注**：含 keynote 视频链接与逐条论证。

### Lenny’s Podcast: Coding is solved—now what do we do?

与 Lenny Rachitsky 的第二次对谈：编码被“解决”之后，工程师剩下的价值是判断力、取舍、性能与安全意识，以及人独有的 agency。

- **类型**：博客　**作者**：Simon Willison　**日期**：2026-11-29
- **篇幅**：约 620 词
- **原文**：<https://simonwillison.net/2026/Nov/29/lennys-podcast/>
- **本地**：02-ai-industry/2026-11-29-lennys-podcast-coding-is-solved/
  - [article.md](02-ai-industry/2026-11-29-lennys-podcast-coding-is-solved/article.md) — 5 KB
  - [original.html](02-ai-industry/2026-11-29-lennys-podcast-coding-is-solved/original.html) — 20 KB
- **备注**：附 19 个话题的时间轴索引。

### The Artificial Monkey Mind · The one thing necessary

作者把 LLM 比作'人工妄念'：人脑天生的'做'模式会编造事实、急于附和，而 LLM 恰好善于迎合并显得笃定，两种妄念相互强化，让人更容易被带走。他主张把正念中'觉察自己已被带走'的能力用于与 LLM 相处——让模型讲大白话、只让它做规划而自己动手、并主动限制使用频率；同时警告长期把编码外包给模型，会让自己逐渐失去对代码的熟悉与掌控。

- **类型**：博客　**作者**：　**日期**：2026-11-24
- **篇幅**：约 1,387 词
- **原文**：<https://eamonnsullivan.co.uk/posts/the-artificial-monkey-mind/>
- **本地**：02-ai-industry/2026-11-24-artificial-monkey-mind/
  - [article.md](02-ai-industry/2026-11-24-artificial-monkey-mind/article.md) — 8 KB
  - [original.html](02-ai-industry/2026-11-24-artificial-monkey-mind/original.html) — 12 KB
- **备注**：作者为即将退休的资深工程师，观点偏个人实践，非实证研究

### LLM agents work for their parent companies, not for you

作者用自己写的 Bandcamp 找歌 skill 被 Claude 拒绝绕过验证、却肯帮他下载 YouTube 盗版歌的经历，论证前沿模型的拒答与行为边界服务的是母公司（版权、合规、品牌）而非用户：真正该警惕的不是「不肯帮忙」，而是模型随时可被母公司或政府改写的「忠诚度」，因此他想要一台跑本地模型的 homelab。

- **类型**：博客　**作者**：Michael Harley　**日期**：2026-11-01
- **篇幅**：约 1,554 词
- **原文**：<https://michaelharley.net/posts/2026/11/01/llm-agents-work-for-their-parent-companies-not-for-you/>
- **本地**：02-ai-industry/2026-11-01-llm-agents-serve-parent-companies/
  - [article.md](02-ai-industry/2026-11-01-llm-agents-serve-parent-companies/article.md) — 15 KB
  - [original.html](02-ai-industry/2026-11-01-llm-agents-serve-parent-companies/original.html) — 71 KB
- **备注**：HN 1038 分 / 413 评论；文末含 6 条评论

### Local models are good enough now — alec potluri

作者称 24GB 消费级显卡上跑的量化开源小模型（Qwen3.8-27B、Inkling 2 Mini）已能胜任其全部日常任务，200K 上下文够用，主张本地推理是对"托管模型断供/涨价"的长期对冲；代价是只能排队串行跑 agent，需要自建调度器。

- **类型**：博客　**作者**：　**日期**：2026-12-06
- **篇幅**：约 1,215 词
- **原文**：<https://www.potluria.com/blog/local-models-are-good-enough-now>
- **本地**：02-ai-industry/2026-12-06-local-models-are-good-enough/
  - [article.md](02-ai-industry/2026-12-06-local-models-are-good-enough/article.md) — 8 KB
  - [original.html](02-ai-industry/2026-12-06-local-models-are-good-enough/original.html) — 10 KB
- **备注**：RSS 声明 canonical 为 potluri.dev（本站不可达），potluria.com 内容一致；作者 Alec Potluri，2026-12-06

## 03 · 软件工程与测试

测试方法论：分类词汇、性质测试与随机测试。

### A Better Vocabulary for Testing

用 scope / purpose / hypothesis / oracle / method 五个维度替代 unit / integration / e2e 的模糊分类，让测试选择变成可推导的设计决策，并主张随机测试与性质测试。

- **类型**：博客　**作者**：Alperen Keles　**日期**：2025-08-16
- **篇幅**：约 4,174 词
- **原文**：<https://alperenkeles.com/posts/vocab-for-testing/>
- **本地**：03-software-engineering/2025-08-16-a-better-vocabulary-for-testing/
  - [article.md](03-software-engineering/2025-08-16-a-better-vocabulary-for-testing/article.md) — 25 KB
  - [original.html](03-software-engineering/2025-08-16-a-better-vocabulary-for-testing/original.html) — 32 KB

### LLM UI Smells & How to Avoid Them

把电影里"无动机的运镜"类比到 AI 生成的前端：LLM 因统计趋中、RLHF 偏好浮夸、上下文泄漏，惯于堆砌等宽字眉标、紫色渐变、脉冲徽章、emoji 和营销式文案；文中给出 8 类"UI 味道"的成因与改法，核心原则是每个像素都要有动机，只会宣告作者懂设计的元素就该删掉。

- **类型**：博客　**作者**：birep　**日期**：2026-12-06
- **篇幅**：约 1,585 词
- **原文**：<https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb>
- **本地**：03-software-engineering/2026-12-06-llm-ui-smells/
  - [article.md](03-software-engineering/2026-12-06-llm-ui-smells/article.md) — 10 KB
  - [original.html](03-software-engineering/2026-12-06-llm-ui-smells/original.html) — 203 KB
- **备注**：GitHub Gist，2026-12-06 创建、12-07 最后修订（7 个版本）；作者仅署 GitHub 用户名 birep

## 04 · 科研方法与学术生涯

科研的长期主义：无用之用，以及 AI 时代如何做研究、带学生。

### Advice for Young Researchers

给博士生与博士后的建议：警惕“理解债”（understanding debt），主动寻找摩擦，把研究当艺术来经营个人风格；AI 能代笔，但不能替你理解。

- **类型**：文章　**作者**：Julian Togelius　**日期**：2026-11-10
- **篇幅**：约 3,003 词
- **原文**：<http://togelius.blogspot.com/2026/11/advice-for-young-researchers.html>
- **本地**：04-research-practice/2026-11-10-advice-for-young-researchers/
  - [article.md](04-research-practice/2026-11-10-advice-for-young-researchers/article.md) — 17 KB
- **备注**：原站（Blogspot）在当前网络不可达，正文取自完整转载镜像。 获取说明见 [PROVENANCE.md](04-research-practice/2026-11-10-advice-for-young-researchers/PROVENANCE.md)。

### The Usefulness of Useless Knowledge

Flexner 1939 年的经典短文：看似“无用”的好奇心驱动研究，最终往往产生最大的实用价值；为不受功利的学术自由辩护。

- **类型**：文章　**作者**：Abraham Flexner　**日期**：1939-06
- **篇幅**：9 页
- **原文**：<https://www.ias.edu/sites/default/files/library/UsefulnessHarpers.pdf>
- **本地**：04-research-practice/1939-the-usefulness-of-useless-knowledge/
  - [UsefulnessHarpers.pdf](04-research-practice/1939-the-usefulness-of-useless-knowledge/UsefulnessHarpers.pdf) — 2.8 MB
  - [UsefulnessHarpers.txt](04-research-practice/1939-the-usefulness-of-useless-knowledge/UsefulnessHarpers.txt) — 33 KB
- **备注**：Harper's Magazine, issue 179（1939 年 6/11 月号）；IAS 提供的扫描版 PDF。

## 05 · 科技产业与商业

硅谷的商业逻辑变迁，以及 AI 经济的机制设计。

### What Happened to Silicon Valley?

2026 年 Margaret Levi 政治经济学讲座：硅谷如何从“创造价值”滑向“攫取价值”——股东资本主义、垄断与炒作；并提出 AI 应成为共享的媒介而非收费公路。

- **类型**：演讲　**作者**：Tim O’Reilly　**日期**：2026-11-20
- **篇幅**：约 6,242 词
- **原文**：<https://www.oreilly.com/radar/what-happened-to-silicon-valley/>
- **本地**：05-tech-industry/2026-11-20-what-happened-to-silicon-valley/
  - [article.md](05-tech-industry/2026-11-20-what-happened-to-silicon-valley/article.md) — 38 KB
- **备注**：原站返回 403（Akamai 风控），正文取自完整转载镜像。 获取说明见 [PROVENANCE.md](05-tech-industry/2026-11-20-what-happened-to-silicon-valley/PROVENANCE.md)。

### New Chip Alert: The ESP8266 WiFi Module (It’s $5)

记录约 5 美元的 ESP8266 Wi-Fi 模组如何进入海外创客视野，及开发者如何补足英文文档和库。

- **类型**：博客　**作者**：Brian Benchoff　**日期**：2014-08-26
- **篇幅**：约 8,013 词
- **原文**：<https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/>
- **本地**：05-tech-industry/2014-08-26-esp8266-five-dollar-wifi-module/
  - [article.md](05-tech-industry/2014-08-26-esp8266-five-dollar-wifi-module/article.md) — 87 KB
  - [original.html](05-tech-industry/2014-08-26-esp8266-five-dollar-wifi-module/original.html) — 325 KB

### Nabu Casa has acquired ESPHome

记录 Nabu Casa 收购第三方开源项目 ESPHome，以及 YAML 配置如何降低 ESP8266 和 ESP32 接入 Home Assistant 的门槛。

- **类型**：博客　**作者**：Paulus Schoutsen　**日期**：2021-03-18
- **篇幅**：约 501 词
- **原文**：<https://www.home-assistant.io/blog/2021/03/18/nabu-casa-has-acquired-esphome/>
- **本地**：05-tech-industry/2021-03-18-nabu-casa-acquires-esphome/
  - [article.md](05-tech-industry/2021-03-18-nabu-casa-acquires-esphome/article.md) — 4 KB
  - [original.html](05-tech-industry/2021-03-18-nabu-casa-acquires-esphome/original.html) — 36 KB

### Espressif Acquires Majority Stake in M5Stack, Enhancing AIoT Ecosystem

乐鑫宣布控股 M5Stack，利用基于 ESP32 的模块化硬件、低代码工具和开发者社群拓宽物联网原型与商用渠道。

- **类型**：文章　**作者**：Espressif Systems　**日期**：2024-04-22
- **篇幅**：约 323 词
- **原文**：<https://www.espressif.com/en/news/Espressif_Acquires_M5Stack>
- **本地**：05-tech-industry/2024-04-22-espressif-acquires-m5stack/
  - [article.md](05-tech-industry/2024-04-22-espressif-acquires-m5stack/article.md) — 3 KB
  - [original.html](05-tech-industry/2024-04-22-espressif-acquires-m5stack/original.html) — 67 KB
- **备注**：公司公告。

### Meet the Espressif Developer Portal

乐鑫技术作者回顾第三方创客如何普及 ESP 产品，并说明新门户如何整合文档、论坛、视频与社区投稿。

- **类型**：博客　**作者**：Kirill Chalov　**日期**：2024-05-13
- **篇幅**：约 996 词
- **原文**：<https://developer.espressif.com/blog/meet-espressif-developer-portal/>
- **本地**：05-tech-industry/2024-05-13-espressif-developer-portal/
  - [article.md](05-tech-industry/2024-05-13-espressif-developer-portal/article.md) — 10 KB
  - [original.html](05-tech-industry/2024-05-13-espressif-developer-portal/original.html) — 59 KB

### Espressif Systems Integrated in Xiaomi’s Plans for IoT Development

乐鑫记录 ESP8266、ESP32 进入小米 IoT 平台，以及小米推出 ESP32 开发板、模组和 SDK 的早期商业合作。

- **类型**：文章　**作者**：Espressif Systems　**日期**：2017-12-05
- **篇幅**：约 542 词
- **原文**：<https://www.espressif.com/en/news/Espressif_Systems_Integrated_in_Xiaomi_Plans_for_IoT_Development>
- **本地**：05-tech-industry/2017-12-05-espressif-xiaomi-iot/
  - [article.md](05-tech-industry/2017-12-05-espressif-xiaomi-iot/article.md) — 4 KB
  - [original.html](05-tech-industry/2017-12-05-espressif-xiaomi-iot/original.html) — 69 KB
- **备注**：公司发布的英文版本。

### ESP RainMaker Released

乐鑫发布 ESP RainMaker，把设备固件、手机应用和云端能力接到同一套开发流程，缩短联网产品的原型开发。

- **类型**：文章　**作者**：Espressif Systems　**日期**：2020-04-15
- **篇幅**：约 592 词
- **原文**：<https://www.espressif.com/en/news/ESP-RainMaker>
- **本地**：05-tech-industry/2020-04-15-espressif-rainmaker/
  - [article.md](05-tech-industry/2020-04-15-espressif-rainmaker/article.md) — 4 KB
  - [original.html](05-tech-industry/2020-04-15-espressif-rainmaker/original.html) — 68 KB
- **备注**：公司产品发布。

### Espressif Launches a One-Stop Matter Solution

乐鑫推出基于开源 Matter SDK 的一站式方案，组合无线芯片、模组和开发工具来加速兼容设备产品化。

- **类型**：文章　**作者**：Espressif Systems　**日期**：2022-07-05
- **篇幅**：约 535 词
- **原文**：<https://www.espressif.com/en/news/ESP_Matter_Solution>
- **本地**：05-tech-industry/2022-07-05-espressif-matter-solution/
  - [article.md](05-tech-industry/2022-07-05-espressif-matter-solution/article.md) — 5 KB
  - [original.html](05-tech-industry/2022-07-05-espressif-matter-solution/original.html) — 69 KB
- **备注**：公司产品发布。

### Espressif Documentation MCP Server: Power Your AI Agents with Espressif Docs

乐鑫为 AI 编程工具开放官方文档检索，使 ESP32 开发中的实现、排查和迁移可引用对应技术资料。

- **类型**：博客　**作者**：Wang Ning　**日期**：2026-04-08
- **篇幅**：约 3,065 词
- **原文**：<https://developer.espressif.com/blog/2026/04/doc-mcp-server/>
- **本地**：05-tech-industry/2026-04-08-espressif-documentation-mcp/
  - [article.md](05-tech-industry/2026-04-08-espressif-documentation-mcp/article.md) — 26 KB
  - [original.html](05-tech-industry/2026-04-08-espressif-documentation-mcp/original.html) — 104 KB

### Introducing ESP ZeroCode AI

乐鑫发布浏览器内的 ESP ZeroCode AI，把自然语言需求、ESP-IDF 固件构建、仿真和真机验证串成原型流程。

- **类型**：博客　**作者**：Chirag Atal, Kedar Sovani, Amey Inamdar　**日期**：2026-11-27
- **篇幅**：约 1,263 词
- **原文**：<https://developer.espressif.com/blog/2026/11/introducing-esp-zerocode-ai/>
- **本地**：05-tech-industry/2026-11-27-esp-zerocode-ai/
  - [article.md](05-tech-industry/2026-11-27-esp-zerocode-ai/article.md) — 13 KB
  - [original.html](05-tech-industry/2026-11-27-esp-zerocode-ai/original.html) — 97 KB

### What is the ESP Component Registry?

介绍 ESP-IDF 组件与依赖管理的机制，以及乐鑫和第三方开发者如何通过公开注册表发布和复用代码。

- **类型**：博客　**作者**：Pedro Minatel　**日期**：2024-11-08
- **篇幅**：约 1,285 词
- **原文**：<https://developer.espressif.com/blog/2024/10/what-is-the-esp-registry/>
- **本地**：05-tech-industry/2024-11-08-esp-component-registry/
  - [article.md](05-tech-industry/2024-11-08-esp-component-registry/article.md) — 12 KB
  - [original.html](05-tech-industry/2024-11-08-esp-component-registry/original.html) — 67 KB

### The era of open voice assistants has arrived

Home Assistant 从开放语音项目推出基于 ESP32-S3 的 Voice Preview Edition，展示第三方生态如何把社区成果做成商用硬件。

- **类型**：博客　**作者**：Paulus Schoutsen　**日期**：2024-12-19
- **篇幅**：约 1,940 词
- **原文**：<https://www.home-assistant.io/blog/2024/12/19/voice-preview-edition-the-era-of-open-voice/>
- **本地**：05-tech-industry/2024-12-19-home-assistant-open-voice/
  - [article.md](05-tech-industry/2024-12-19-home-assistant-open-voice/article.md) — 14 KB
  - [original.html](05-tech-industry/2024-12-19-home-assistant-open-voice/original.html) — 47 KB

### 乐鑫科技开发者生态助力客户结构优化 上半年前五大客户销售占比降至20.32%

乐鑫开发者生态与客户结构分析：2026H1前五大客户占比降至20.32%，GitHub ESP32项目21.6万个，境外收入占比升至32.26%，直销仍超七成。

- **类型**：文章　**作者**：　**日期**：2026-12-03
- **篇幅**：约 308 词
- **原文**：<http://app.myzaker.com/news/article.php?pk=6b114c247f780ba576000005>
- **本地**：05-tech-industry/2026-12-03-espressif-developer-ecosystem-customer-structure/
  - [article.md](05-tech-industry/2026-12-03-espressif-developer-ecosystem-customer-structure/article.md) — 10 KB
  - [original.html](05-tech-industry/2026-12-03-espressif-developer-ecosystem-customer-structure/original.html) — 72 KB

### “ARR” stands for “Fraud”

批评 AI 与创投圈滥用“ARR”（年化流水）：拿最好的单日营收乘 365 外推出大数字（如 OpenAI 把 Cyber Monday 年化），机制上与安然的 mark-to-market 会计同构；而它刻意沿用了“年度经常性收入”这个难以造假的旧指标的名字与缩写，说明这是有意的欺骗而非口误，媒体与投资人不该继续转述。

- **类型**：博客　**作者**：chris maddox　**日期**：2026-12-06
- **篇幅**：约 1,579 词
- **原文**：<https://maddo.xxx/thoughts/arr-stands-for-fraud.html>
- **本地**：05-tech-industry/2026-12-06-arr-stands-for-fraud/
  - [article.md](05-tech-industry/2026-12-06-arr-stands-for-fraud/article.md) — 9 KB
  - [original.html](05-tech-industry/2026-12-06-arr-stands-for-fraud/original.html) — 15 KB
- **备注**：正文以 OpenAI 的 Cyber Monday 年化为例，并与安然的 mark-to-market 会计类比

## 会话溯源

| 文献 | 来源会话 |
| --- | --- |
| Harness Engineering: Anatomy, Architecture, and Evolution of… | `b16a4469` |
| OS-Omni: Benchmarking Generalist Computer-Using Agents on Lo… | `6b01965c` |
| Three LLM inflection points in twelve months | `e7a9f997` |
| Lenny’s Podcast: Coding is solved—now what do we do? | `5f992c90` |
| A Better Vocabulary for Testing | `d7abade4` |
| Advice for Young Researchers | `f63424bf` |
| The Usefulness of Useless Knowledge | `e79c304f` |
| What Happened to Silicon Valley? | `a91ff13b` |
| The Artificial Monkey Mind · The one thing necessary | `—` |
| LLM agents work for their parent companies, not for you | `—` |
| New Chip Alert: The ESP8266 WiFi Module (It’s $5) | `—` |
| Nabu Casa has acquired ESPHome | `—` |
| Espressif Acquires Majority Stake in M5Stack, Enhancing AIoT… | `—` |
| Meet the Espressif Developer Portal | `—` |
| Espressif Systems Integrated in Xiaomi’s Plans for IoT Devel… | `—` |
| ESP RainMaker Released | `—` |
| Espressif Launches a One-Stop Matter Solution | `—` |
| Espressif Documentation MCP Server: Power Your AI Agents wit… | `—` |
| Introducing ESP ZeroCode AI | `—` |
| What is the ESP Component Registry? | `—` |
| The era of open voice assistants has arrived | `—` |
| 乐鑫科技开发者生态助力客户结构优化 上半年前五大客户销售占比降至20.32% | `—` |
| “ARR” stands for “Fraud” | `—` |
| Local models are good enough now — alec potluri | `ai-resea` |
| LLM UI Smells & How to Avoid Them | `ai-resea` |
| The components of agent memory | `—` |

会话记录位于 `~/.dsh/sessions/--Users-ritchie-dev-ai-claude-code-ai-research--/`，
解压 `session.v4.jsonl.zstd` 后提取用户消息中的链接即可得到候选清单。

## 获取方式与校验

- **PDF**：直接下载原始文件（arXiv / IAS），`pdftotext` 生成同名 `.txt` 便于全文检索。
- **HTML**：保存 `original.html` 原始页面，并抽取 `article.md`（YAML front matter + 正文 Markdown）。
- **镜像**：原站不可达时，正文取自带 `canonical_url` 的完整转载，未改写内容，
  并在条目目录下附 `PROVENANCE.md` 说明抓取失败原因。

PDF 完整性（sha256）：

| 文件 | sha256 |
| --- | --- |
| `01-ai-agents/harness-engineering-2609.00006/2609.00006.pdf` | `e81b5a4855adda8cc5e46db0a05cd69e0d0d542bd49cec6b157c17e6001395d7` |
| `01-ai-agents/os-omni-2611.34232/2611.34232.pdf` | `d07d9144b19abec26352ffe1bb34d76e7ab0e01695017a6326dbe42407bf24fb` |
| `04-research-practice/1939-the-usefulness-of-useless-knowledge/UsefulnessHarpers.pdf` | `3c55b894429ddec5a47f893fc2babd875899cd32e3be78e8f1e4e45f269254ce` |

博客正文的标题、作者、日期、原文链接写在 `article.md` 的 front matter 中，可直接被静态站点或脚本读取；
全部元数据的机器可读版本见 [MANIFEST.json](MANIFEST.json)。新增文献的流程见仓库根目录 `AGENTS.md`。
