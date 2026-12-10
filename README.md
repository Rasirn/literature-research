# Literature Research Skill

**问题驱动的学术文献调研工作流** · v0.1.0

理解一篇论文，理解一类研究，看清一个领域，找到值得研究的问题，并构建有证据支撑的论文故事线。不是自动堆叠论文摘要，也不是自动证明某项创新成立。

适用于领域探索、技术专题、研究选题、单篇精读、论文定位、Related Work 写作及增量调研。默认中文研究笔记，正式文稿语言按任务指定。通用规范不绑定具体研究方向或搜索工具。

## 网页端 ChatGPT：推荐单文件入口

在 GitHub 发布本仓库后，打开 [WEB-SKILL.md](WEB-SKILL.md)，复制其 Raw 文件地址并与任务一起发送给 ChatGPT。地址格式如下（替换为实际账号、仓库名与分支）：

```text
https://raw.githubusercontent.com/<owner>/literature-research/main/WEB-SKILL.md
```

推荐使用方式：

```text
请阅读并在本轮任务中采用以下 literature-research Skill 的完整规范：
<WEB-SKILL.md 的实际 Raw URL>

调研主题：……
研究目的：……
核心问题与优先级：……
本轮阶段：……
所需产物：……
已有材料或约束（如有）：……
```

不需要填写所有字段，直接说明研究任务即可。若已有项目文档，请一并提供。也可以发送仓库主页，明确要求先读取 `WEB-SKILL.md`，但直接发送 Raw URL 更少依赖多文件发现。

`WEB-SKILL.md` 是完整的可移植指令文本，包含核心工作流、全部参考规范和模板。不依赖脚本或其他仓库文件即可理解并执行。网页端需要实际具备并成功使用联网读取能力；链接不等同于安装 Skill、授权访问私有仓库或保证自动激活。若读取失败、内容截断或仓库不公开，请下载该 Markdown 并上传至会话，或提供完整文件内容。需要固定行为版本时，将 URL 中的 `main` 替换为实际 commit SHA 或已创建的版本 tag。

## Codex 等支持 Agent Skills 的本地环境

本仓库根目录为标准 Skill 目录：`SKILL.md` + `references/` + `assets/`。例如在 macOS/Linux 中，克隆到 Codex 用户级 Skill 目录（替换仓库地址）：

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/<owner>/literature-research.git ~/.agents/skills/literature-research
```

也可放在当前项目的 `.agents/skills/literature-research/` 下，按实际客户端的 Skill 发现机制使用。确保目录名为 `literature-research`，并在新会话中确认客户端能够发现它。之后可在任务中显式调用：

```text
使用 $literature-research 对……开展文献调研。本轮只完成核心文献检索与初步分类。
```

调研本身不依赖 Python、特定 API、插件或付费数据库；是否能够检索及获取全文取决于 Agent 的可用工具和访问权限。Python 3.9+ 仅用于仓库维护和静态检查。

## 核心工作流

研究规划 → 文献获取 → 单篇理解 → 动态归类 → 跨论文综合 → 研究定位 → 正式写作。

发现未知路线、冲突证据或创新性重合时回到检索与分析。支持从任意阶段进入；普通单篇阅读无需生成完整调研项目。关键研究决策与研究者讨论，常规研究步骤自主完成。

完整调研默认采用 Markdown + BibTeX，按需要形成五类文档：文献索引、单篇笔记、专题研究综述、研究定位与证据链、Related Work。另以轻量调研简报保存研究范围及续研边界。文档职责明确、信息不重复搬运；只交付任务所需产物。具体项目材料与本通用 Skill 独立保存。

## 仓库结构

```text
literature-research/
├── SKILL.md             # 标准 Skill 入口
├── WEB-SKILL.md         # 自动合并的网页端单文件入口
├── references/          # 规划、检索、精读、综合、证据、续研、写作与质检
├── assets/              # 简报、索引、笔记、综述、证据矩阵模板
├── scripts/             # 单文件生成与静态验证
├── tests/               # 行为验收场景（需使用 Agent 实测）
├── .github/workflows/   # 自动静态检查
├── CHANGELOG.md
└── README.md
```

## 维护与验证

编辑 `SKILL.md`、`references/` 或 `assets/` 后，重新生成网页端版本，不直接编辑 `WEB-SKILL.md`：

```bash
python3 scripts/build_web_skill.py
python3 scripts/validate.py
```

静态验证检查核心元数据、目录命名、资源链接、文件覆盖、版本和网页合并文件一致性。GitHub Actions 对推送及 PR 运行相同的检查。静态检查不等同于真实研究行为评估；使用 [行为验收场景](tests/scenarios.md) 对实际 Agent 输出进行测试后再发布稳定版本。

版本策略：0.1.x 固化当前工作流并修复实际发现的问题，后续通过跨研究领域的真实调研任务逐步完善。修改工作流时同步版本号、变更记录、相关测试及单文件版本；避免为解决一个项目特例而把领域结论写入通用规范。

格式参考：[Agent Skills Specification](https://agentskills.io/specification)、[OpenAI Skills 指南](https://developers.openai.com/plugins/build/skills)。
