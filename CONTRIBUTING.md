# 维护与贡献

## 修改规范

`SKILL.md` 是核心入口；`references/` 保存按阶段加载的详细规则；`assets/` 提供非强制性的记录模板。具体研究项目的数据、未发表方法和私有论文不应写入通用 Skill 或公开示例。

更新规则前先判断是否确有通用价值。优先修复真实调研任务暴露的问题，避免无意义地增加步骤、字段和文档。新增规则应与核心约束、写作规范及验收场景一致。

## 本地验证

Python 3.9+，无需额外依赖。在名为 `literature-research` 的仓库目录执行：

```bash
python3 scripts/build_web_skill.py
python3 scripts/build_web_skill.py --check
python3 scripts/validate.py
```

`WEB-SKILL.md` 由源文件自动合并，不应直接修改。GitHub Actions 对推送和 Pull Request 执行静态验证。检查通过只代表结构和内容一致性通过，不证明 Agent 的检索、分析和写作能力。

## 示例与行为评估

公开示例必须使用可追溯的真实研究资料，标记阅读深度、明确范围和证据边界；不得把未执行的实验或模拟结果冒充研究发现。增加示例时检查引用与原文是否一致。

按 [tests/scenarios.md](tests/scenarios.md) 在实际 Agent 中运行相关场景，记录输入、版本、可用工具、输出及失败案例。对行为问题进行定向修复，必要时跨领域复测。未执行的场景不标记为通过。

## 版本发布

同步更新 `SKILL.md` 中的版本号、README 和 CHANGELOG，再生成网页端版本并通过检查。正式发布时创建对应 tag；需要固定网页端行为版本的用户可将 Raw URL 中的 `main` 换为该 tag 或 commit SHA。未经验证的跨 Agent 兼容性不作为发布宣传。

项目采用 [Agent Skills 规范](https://agentskills.io/specification) 的目录和元数据形式。具体客户端支持情况请查阅其官方文档。
