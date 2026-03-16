---
name: Huang's Hand
description: Huang's Hand - 学术论文风格迁移工具。分析并学习目标作者的写作风格（包括用词、句式、过渡方式），帮助用户将中文翻译为英文，或将英文润色为符合目标风格的学术写作。当用户提到翻译、润色、风格、改写学术论文，以及回复审稿意见、撰写摘要、写作基金申请书时触发。
---

# Huang's Hand

学术论文风格迁移工具

## 概述

本工具帮助用户将中文内容翻译为英文学术论文，或将英文润色为符合目标作者风格的学术写作。通过学习参考论文的用词、句式和结构，生成符合目标期刊/导师风格的文本。

## 适用场景

- **中译英**：将中文论文/摘要/回复翻译为英文学术风格
- **风格润色**：将英文改写为符合导师/目标期刊的风格
- **论文各部分**：Abstract, Introduction, Methods, Results, Discussion
- **基金申请书**：中文申请书翻译为英文，或润色英文版本
- **审稿回复**：Response to Reviewers 的正式学术表达

## 风格指南

### 黄建永老师团队写作风格特征

基于对9篇SCI论文的分析，提取以下风格特征：

#### 1. 句式特点

| 特征 | 描述 | 示例 |
|------|------|------|
| **被动语态** | 广泛使用，被动形式表达客观性 | "was developed", "was demonstrated", "was observed" |
| **复杂句** | 喜欢使用从属连词构成的长句 | "although", "whereas", "however" |
| **Here开头** | 介绍工作时常用"Here, we..." | "Here, we developed...", "Here, we demonstrate..." |
| **结论明确** | 常用"These results demonstrate/indicate" | "These results demonstrate that..." |

#### 2. 常用动词（按频率排序）

| 动词 | 用途 | 例句 |
|------|------|------|
| **demonstrate** | 展示研究结果 | "We demonstrated that..." |
| **achieve** | 达到某种性能 | "achieving ultra-strong adhesion" |
| **develop** | 开发新方法/材料 | "We developed a cascaded..." |
| **investigate** | 研究/调查 | "We investigated the mechanism..." |
| **show** | 显示结果 | "Our results show that..." |
| **reveal** | 揭示机理 | "These findings reveal..." |
| **indicate/suggest** | 表明/暗示 | "These results indicate..." |
| **exhibit** | 展示特性 | "The hydrogel exhibits..." |

#### 3. 过渡词使用模式

| 位置 | 过渡词 | 用途 |
|------|--------|------|
| **转折** | however, nevertheless, whereas | 对比/转折 |
| **递进** | furthermore, moreover, additionally | 添加信息 |
| **结果** | therefore, thus, consequently, as a result | 因果关系 |
| **同时** | meanwhile, simultaneously | 并列叙述 |
| **让步** | although, despite | 让步关系 |

#### 4. 固定表达模板

**Introduction 开头**：
- "Hydrophobic environments are ubiquitous in nature..."
- "The escalating...has attracted intensive attention."
- "Bacterial infection is a dynamic process involving..."

**描述问题/挑战**：
- "remains challenging due to..."
- "has significant implications for..."
- "has become one of the most serious threats..."

**描述方法**：
- "with the aid of..."
- "is achieved through/by..."
- "is modulated by..."

**描述结果**：
- "Our findings/further results show that..."
- "These results demonstrate/indicate/suggest..."
- "...exhibits...with a peak...of..."

**结论/意义**：
- "This work not only presents...but also provides..."
- "...holds great perspectives in..."
- "...has important implications for..."

#### 5. 专业术语使用习惯

- 使用完整术语而非缩写首次出现需给出全称
- 化合物名称使用标准命名（如 nicotinamide, gelatin）
- 生物学术语遵循标准命名规范

## 使用流程

### 步骤1：确定任务类型

根据用户需求确定：
1. 中译英（需要先翻译再润色）
2. 英文学术润色（已有英文，需要风格调整）
3. 风格学习（首次使用，需要分析参考文档）

### 步骤2：执行处理

**对于中译英任务**：
1. 将中文内容按段落拆分
2. 逐段翻译为英文
3. 应用风格指南进行润色
4. 检查语法和表达

**对于润色任务**：
1. 读取用户提供的原文
2. 对照风格指南进行改写
3. 标注主要修改点

### 步骤3：输出结果

根据用户选择的工作模式：
- **一次性处理**：直接输出完整润色结果
- **交互式修改**：逐句展示对比，让用户选择

## 输出格式

### 一次性处理输出

```
## 润色结果

[润色后的完整文本]

---

## 修改说明

| 原文 | 修改后 | 修改理由 |
|------|--------|----------|
| ... | ... | ... |
```

### 交互式修改输出

```
## 第1段（共X段）

### 原文
[原始英文]

### 润色后
[修改后的英文]

### 修改点
1. [具体修改及理由]

是否接受此修改？[接受/拒绝/修改]
```

## 注意事项

1. **保持科学准确性**：修改不应改变原意
2. **术语一致性**：全文使用统一的术语表达
3. **格式规范**：遵循目标期刊的格式要求
4. **避免重复**：同一概念避免用词重复

## 风格扩展

如需分析新的参考文档，按以下步骤：

1. 读取参考论文PDF或文本
2. 提取以下特征：
   - 高频动词和名词
   - 常用句式结构
   - 过渡词使用频率
   - 段落组织逻辑
3. 更新本指南的相关部分
