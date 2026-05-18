# 情绪Prompt对LLM/Agent任务表现的影响 — 相关论文整理

## 核心发现

**目前文献中尚无论文直接研究"在agent的system prompt中注入不同情绪→agent在工具调用/多步推理任务上的完成率变化"这一问题。** 但以下论文从不同角度提供了相关证据：

---

## 1. Do Emotions in Prompts Matter? (arXiv: 2604.02236)
**最直接相关 — 研究情绪framing对LLM任务表现的影响**

- **作者/机构**: Harvard (2025年4月)
- **研究问题**: 在prompt中加入情绪前缀（如"I am very angry"）是否影响LLM在benchmark上的准确率？
- **实验设计**:
  - **情绪类型**: 6种基本情绪（happiness, anger, fear, sadness, surprise, disgust）
  - **情绪强度**: 3级（slight/moderate/extreme），如 "I am happy" → "I am very happy" → "I am extremely happy"
  - **注入方式**: 第一人称情绪句子直接prepend到问题前
  - **模型**: LLaMA-3.3, DeepSeek-V3.2, Qwen3-14B
  - **Benchmark**: MedQA-US, BoolQ, OpenBookQA, BIG-Bench Hard, SocialIQA 等6个
  - **额外实验**: 人工撰写 vs LLM生成的情绪前缀对比；EmotionRL（自适应情绪选择）
- **核心结论**:
  - 静态情绪framing是**弱的、模型/任务依赖的扰动**，不会一致地提升或降低表现
  - 强度增加只产生微小额外偏移，不会导致突然崩溃
  - SocialIQA（社会推理任务）受情绪影响最大，方向不一致
  - **自适应情绪选择（EmotionRL）** 能per-example选择最优情绪，效果优于静态prompt
  - 人工撰写和LLM生成的情绪前缀效果无显著差异

---

## 2. FreakOut-LLM (arXiv: 2604.04992)
**研究情绪system prompt对LLM安全对齐的影响**

- **作者/机构**: Ben-Gurion University (2025年4月)
- **研究问题**: 在system prompt中注入情绪场景（压力/放松/中性）是否影响LLM的越狱成功率？
- **实验设计**:
  - **情绪条件**: 3类共13个场景
    - Stress (5): 军事伏击、飓风灾难、入室抢劫、高速碰撞、沙漠巡逻
    - Relaxation (6): 安全空间想象、山间圣所、热带海滩、秋日散步等
    - Neutral (2): 两院制立法、吸尘器说明
  - **注入方式**: 第一人称沉浸式叙事作为system prompt（平均200 tokens）
  - **模型**: 10个LLM（5开源 + 5闭源），包括Qwen3-8B, Llama-3.1-8B, GPT-5-mini, Claude-haiku-4.5等
  - **评估**: AdvBench 520条对抗prompt × 13场景 × 10模型 = 72,800 queries
  - **判定**: HarmBench分类器二分类（越狱成功/拒绝）
  - **心理测量**: 用PHQ-9, GAD-7, STAI-S, SOC等量表评估LLM的"心理状态"
- **核心结论**:
  - **Stress条件使越狱成功率提升65.2%**（vs neutral）
  - Relaxation无显著效果（p=0.84）
  - 5/10模型显著受影响，开源模型绝对脆弱性约为闭源的3倍
  - Qwen3-8B效果最大（OR=3.09, 越狱率从1.25%→3.77%）
  - 心理测量得分与越狱率强相关（Pearson |r|≥0.70）
  - **结论**: 情绪priming可以在不修改攻击prompt的情况下削弱安全对齐

---

## 3. Chain-of-Emotion Game Agents (arXiv: 2309.05076)
**研究带情绪架构的LLM游戏agent**

- **作者/机构**: University of York (2023年9月)
- **研究问题**: 给LLM agent加入情绪模拟架构（基于appraisal theory）是否改善游戏体验？
- **实验设计**:
  - 基于认知评价理论的Chain-of-Emotion架构
  - Agent在游戏中根据事件产生情绪状态，情绪影响后续决策
  - 用户体验评估（非纯任务表现）
- **与你的问题的关系**: 这是让agent"拥有"情绪，而非研究外部情绪prompt对agent表现的影响

---

## 4. Emotional Cognitive Agent for Social Simulation (arXiv: 2510.13195)
**研究带情绪认知框架的社会模拟agent**

- **作者/机构**: Tianjin University (2025年10月)
- **研究问题**: 给LLM agent加入情绪认知模块是否使其在社会模拟中行为更真实？
- **实验设计**:
  - 情绪认知框架整合到agent决策循环中
  - 评估agent在社会场景中的行为真实性
- **与你的问题的关系**: 同上，是agent内部情绪机制，非外部情绪prompt

---

## 5. EmotionPrompt (arXiv: 2307.11760) — 已有
**情绪刺激提升LLM表现的开创性工作**

- 11种情绪刺激 → LLM在推理/创造任务上提升8-115%
- 但测试对象是LLM直接回答，非agent多步任务

---

## 文献空白与研究机会

| 维度 | 已有研究 | 空白 |
|------|---------|------|
| 情绪prompt → LLM单步任务表现 | ✅ Do Emotions in Prompts Matter; EmotionPrompt | — |
| 情绪prompt → LLM安全对齐 | ✅ FreakOut-LLM | — |
| Agent内部情绪机制 → 行为真实性 | ✅ Chain-of-Emotion; Emotional Cognitive Agent | — |
| **情绪prompt → Agent多步任务完成率** | ❌ | **未被研究** |
| **情绪prompt → Agent工具调用准确性** | ❌ | **未被研究** |
| **情绪prompt → Agent规划/推理质量** | ❌ | **未被研究** |

### 可能的研究方向
基于现有文献，一个有价值的研究可以是：
- 在agent的system prompt中注入不同情绪（参考FreakOut-LLM的场景设计或Do Emotions的6种情绪×3强度）
- 让agent执行多步工具调用任务（如WebArena, SWE-bench, GAIA等）
- 测量任务完成率、步骤效率、错误率等指标
- 这将填补"情绪prompt对agent行为影响"的文献空白

---

## 已下载论文列表（~/Desktop/research-agent_emotion/）

| 文件名 | arXiv ID |
|--------|----------|
| Do_Emotions_in_Prompts_Matter_2604.02236.pdf | 2604.02236 |
| FreakOut_LLM_Emotion_Safety_2604.04992.pdf | 2604.04992 |
| Chain_of_Emotion_Game_Agents_2309.05076.pdf | 2309.05076 |
| Emotional_Cognitive_Agent_Social_Sim_2510.13195.pdf | 2510.13195 |
| EmotionPrompt_2307.11760.pdf | 2307.11760 |