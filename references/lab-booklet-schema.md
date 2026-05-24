# Lab Booklet Schema

Use this schema as the default structure for weekly experiment booklets.

## Cover

Include:

- Title.
- Date range.
- User/name field.
- Research topic field.
- Version or generated date.
- Notes field.

## Weekly Overview

Use a table with:

- Date.
- Day.
- Main experiment.
- Research topic.
- Key steps.
- Critical instruments.
- Waiting or overnight steps.
- Risk/safety focus.
- Expected output.

## Weekly Reagent And Consumable Summary

Use separate tables when useful:

- Reagents and solvents.
- Consumables and containers.
- Instruments to reserve.
- Waste containers.

Include totals only when the provided values are clear enough to calculate. If totals are not safe to calculate, write `[待补充]` or `需核对`.

## Daily Experiment Execution Sheet

Every daily sheet must contain these sections in this order:

1. 日期
2. 今日目标
3. 实验前检查
4. 试剂与用量
5. 仪器与耗材
6. 分步流程
7. 时间轴
8. 安全与废液
9. 实验记录
10. 异常情况
11. 当日总结
12. 明日准备

## One Day With Multiple Experiments

If one day includes multiple experiments, keep one daily execution sheet for that date.

Use day-level sections once:

- 日期
- 实验前检查
- 时间轴
- 异常情况
- 当日总结
- 明日准备

Repeat experiment-level sections for each experiment:

- 今日目标
- 试剂与用量
- 仪器与耗材
- 分步流程
- 安全与废液
- 实验记录

Format each experiment as:

```markdown
### 实验 1：实验名称
#### 今日目标
#### 试剂与用量
#### 仪器与耗材
#### 分步流程
#### 安全与废液
#### 实验记录
```

The shared timeline must include an `实验` column so time blocks can be assigned to each experiment.

Do not merge safety or waste details across experiments when the risks differ.

## Placeholder Policy

Formal booklet outputs must not contain template placeholders such as `{{日期}}`, `{{实验}}`, or `{{用量}}`.

Use:

- `[待补充]` for non-critical missing information.
- `[阻塞：需用户确认]` for missing information that affects safety or result validity.
- `[待导师确认]` for literature-derived or unconfirmed experimental conditions.

## Daily Section Details

### 实验前检查

Use checkboxes. Include only items relevant to the day, such as:

- 样品编号确认
- 样品已干燥/粉碎/过筛/预处理
- 关键试剂余量确认
- 玻璃器皿清洗并干燥
- 标签和记录表准备
- 废液瓶准备
- 仪器状态或预约确认

### 试剂与用量

Use a table:

| 试剂/样品 | 规格/浓度 | 用量 | 来源/计算过程 | 备注 |

Show calculation process for calculated amounts. Mark key results `需核对` when required by `calculation-rules.md`.

### 仪器与耗材

Use a table:

| 名称 | 规格/型号 | 数量 | 条件/设置 | 状态 |

### 分步流程

Use numbered steps. Each step should be directly actionable at the bench. Include conditions and timing only when provided or confirmed.

### 时间轴

Use coarse blocks rather than minute-perfect scheduling:

| 时间段 | 操作 | 备注 |

Include waiting, heating, cooling, drying, centrifugation, filtration, dialysis, freeze-drying, or overnight steps when relevant.

### 安全与废液

Use a table or bullets:

- 操作位置
- PPE
- 主要风险
- 废液分类
- 异常处理

If safety or waste information is missing for hazardous reagents, stop and ask.

### 实验记录

Provide blank fields for handwritten notes:

- 实际样品量
- 实际试剂用量
- 实际时间/温度
- 现象记录
- 产物质量/体积/状态
- 后续表征

### 异常情况

Provide blank lines for:

- 偏离方案
- 仪器/样品/试剂问题
- 处理方式

### 当日总结

Provide blank lines for:

- 今日完成情况
- 初步判断
- 需要补做或复查内容

### 明日准备

Provide a short checklist for cross-day continuity.

## Appendix Sections

### 样品编号表

Use:

| 样品编号 | 来源/处理 | 对应实验 | 存放位置 | 备注 |

### 未确认参数

List unresolved blanks and whether they block execution.

### 待导师确认事项

List items that need advisor confirmation, especially literature-derived or safety-sensitive values.

### 版本修改记录

Use:

| 版本 | 日期 | 修改内容 | 修改人 |
