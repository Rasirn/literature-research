# Literature Research

**面向 AI Agent 的问题驱动型学术文献调研 Skill**

[![Validate](https://github.com/Rasirn/literature-research/actions/workflows/validate.yml/badge.svg)](https://github.com/Rasirn/literature-research/actions/workflows/validate.yml) · v0.1.1

[网页端 Skill](WEB-SKILL.md) · [本地 Skill](SKILL.md) · [调研示例](examples/dqn-improvements/README.md) · [维护指南](CONTRIBUTING.md)

Literature Research 帮助研究者使用 ChatGPT、Codex 等 AI Agent 开展文献调研。它不以逐篇总结论文为目标，而是围绕研究问题理解技术机制、比较已有方法、核查关键证据、识别研究空白，并将调研结果转化为有逻辑的学术论述。

适用于领域探索、单篇论文精读、技术专题、研究选题、创新性审查、Related Work 写作及已有文献库的增量更新。研究领域、假设和最终分类由实际任务决定，而不是预先写死在 Skill 中。

## 快速开始

### ChatGPT 网页端（无需安装）

复制以下内容到支持联网读取的 ChatGPT 会话，并替换最后一行的调研任务。

```text
请完整读取并遵循以下 Literature Research Skill：
https://raw.githubusercontent.com/Rasirn/literature-research/main/WEB-SKILL.md

调研 DQN 的典型改进方法，按研究问题梳理技术路线，比较关键机制、实验证据及适用边界。本轮输出专题研究综述和文献索引。
```

也可以直接提供[仓库地址](https://github.com/Rasirn/literature-research)，明确要求先读取 `WEB-SKILL.md`。如果无法访问或内容被截断，请下载 [WEB-SKILL.md 原文件](https://raw.githubusercontent.com/Rasirn/literature-research/main/WEB-SKILL.md) 后上传到会话。链接读取并非原生安装；可用的检索和文件能力取决于当前 Agent。

### Codex 等支持 Agent Skills 的本地环境

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/Rasirn/literature-research.git ~/.agents/skills/literature-research
```

启动新会话，在任务中调用：

```text
使用 $literature-research 调研 DQN 的典型改进方法，重点比较各方法解决的问题及相互关系。
```

以上为 Codex 用户级目录示例；其他 Agent 按其 Skill 发现规则安装即可。调研不依赖特定的学术搜索 API，也不要求安装 Python。Python 仅用于仓库维护。

## 研究工作流

```mermaid
flowchart LR
    A[研究规划] --> B[文献检索]
    B --> C[机制理解]
    C --> D[问题归类]
    D --> E[跨论文比较]
    E --> F[研究定位]
    F --> G[学术写作]
    E -. 补充证据 .-> B
    F -. 创新性与反例核查 .-> B
    classDef main fill:#D7E5F0,stroke:#355979,color:#28323C,stroke-width:1px;
    classDef focus fill:#F6E6D7,stroke:#D99A63,color:#28323C,stroke-width:1.5px;
    class A,B,C,D,G main;
    class E,F focus;
```

| 研究环节 | 核心任务 |
| --- | --- |
| 规划与检索 | 确定问题、范围、优先级与停止条件；定向检索与探索性检索并行 |
| 阅读与理解 | 解释问题成因、核心机制及实验证据，区分作者主张与实际发现 |
| 分类与综合 | 按共同问题动态归类，用统一维度比较技术路线、共识与分歧 |
| 研究定位 | 主动寻找相近机制、反例与创新性冲突；提出有证据支持的研究判断 |
| 写作与维护 | 将证据转化为连贯论述，保留来源和版本，支持断点续研与增量更新 |

工作流可以从任意阶段进入，不要求每次执行全部环节。关键研究方向和论文主线与研究者讨论，普通检索、阅读和整理自主完成。

## 调研产物

| 文档 | 用途 |
| --- | --- |
| 文献索引 | 快速检索和管理论文、分类及阅读状态 |
| 单篇论文笔记 | 讲清关键机制、实验发现与适用边界 |
| 专题研究综述 | 归纳技术路线，比较研究问题与证据 |
| 研究定位与证据链 | 核查创新性、候选研究空白与待验证假设 |
| Related Work | 形成面向论文读者的正式学术论述 |

默认使用 Markdown + BibTeX，只生成任务所需文档。**研究过程追求充分，研究产物追求精炼。** 不逐层重复搬运论文摘要，不记录无价值的执行日志，不为了填写模板而制造内容。重要判断应能追溯到原论文，未验证的假设不能当作事实。

## 调研示例

**[从 DQN 到 Rainbow：不同改进为何能够组合？](examples/dqn-improvements/README.md)**

以公开的强化学习论文为例，区分价值目标、经验采样和价值表示三个研究问题，分析 Rainbow 的组合实验与消融发现。示例展示如何从论文机制和实验证据形成综合判断，而不是给论文逐篇写摘要。

- [专题综述](examples/dqn-improvements/thematic-review.md)：技术路线、相互关系与证据边界。
- [单篇精读](examples/dqn-improvements/papers/prioritized-replay.md)：从均匀采样到优先经验回放的机制。
- [文献索引](examples/dqn-improvements/index.md) · [论点与证据](examples/dqn-improvements/evidence-matrix.md) · [BibTeX](examples/dqn-improvements/references.bib)

这是基于公开原文重点章节的有限范围调研示例，不是完整 DQN 领域综述或跨 Agent 基准测试。

## 仓库结构

```text
literature-research/
├── SKILL.md          # 核心工作流与不可违反的约束
├── WEB-SKILL.md      # 可独立读取的网页端完整规范
├── references/      # 分阶段研究方法和质量规范
├── assets/          # 调研文档模板
├── examples/        # 公开文献调研示例
├── scripts/         # 网页端版本生成、静态检查
└── tests/           # 行为验收场景
```

开发与维护参见 [CONTRIBUTING.md](CONTRIBUTING.md)，版本变更见 [CHANGELOG.md](CHANGELOG.md)。当前版本已提供静态检查与行为验收场景；完整的跨领域、跨 Agent 行为评估仍待实际验证。
