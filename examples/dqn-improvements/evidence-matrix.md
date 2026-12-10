# 论点与证据

| 研究判断 | 原文证据与定位 | 支持范围 |
| --- | --- | --- |
| Double DQN 针对最大化造成的过估计，而非改变回放数据 | [vanhasselt2016](https://arxiv.org/abs/1509.06461) 摘要；[hessel2018](https://ar5iv.labs.arxiv.org/html/1710.02298) Background / Double Q-learning | 机制与报告的实验现象；Double DQN 自身全文尚未核对 |
| 优先采样改变样本分布，需要考虑多样性和偏差修正 | [schaul2016](https://ar5iv.labs.arxiv.org/html/1511.05952) §3.3、式 (1) 及后续偏差修正 | 直接机制证据；不等于所有高误差样本都更有价值 |
| Dueling 将状态价值和动作优势分开表示，再输出 Q 值 | [wang2016](https://ar5iv.labs.arxiv.org/html/1511.06581) §1、Fig. 1 | 直接机制证据；不等于两路内部表征完全可辨识 |
| 不同 DQN 改进能够在特定设置中组合 | [hessel2018](https://ar5iv.labs.arxiv.org/html/1710.02298) Analysis / Comparison to published baselines | 57 游戏实验；不推广为任意组合均有增益 |
| Dueling 和 Double Q-learning 在完整 Rainbow 中的整体边际贡献有限，但游戏间差异明显 | hessel2018 Analysis / Ablation studies，Fig. 3–4 | 反对简单相加的实验依据；不能替代独立方法受控比较 |
| 未来组合方法应考察与现有组件的交互 | 上述机制和消融现象的综合分析 | 实验设计建议，非已验证的新发现或领域 Research Gap |

目前最重要的不确定性是：这些改进的交互效应能否推广到不同环境与训练预算。需要新的受控实验回答；本示例不对此作结论。
