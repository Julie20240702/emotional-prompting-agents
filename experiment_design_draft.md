# 实验设计草案

## 目标
研究不同情绪提示对Agent在多类任务上的行为影响。

## 数据集
- GAIA（已下载）
- ToolBench（待下载）
- WebArena（待下载）

## 任务类型映射
- Planning: WebArena / GAIA
- Search+Verification: GAIA
- Tool-use: ToolBench / GAIA
- Feedback-driven execution: WebArena / SWE-bench

## 核心自变量
- 情绪提示类型：neutral / anxious / confident / frustrated / excited

## 因变量
- 成功率
- 步数
- 工具调用次数
- 时间消耗
- 错误率

## 设计
- 同一任务在不同情绪提示下对比
- 每类任务抽样若干题
- 统一模型、统一工具、统一预算

## 汇报重点
- 情绪是否影响成功率
- 情绪是否影响探索深度与工具使用
- 不同任务类型是否存在差异
