# 类型与字段演化

契约不是一成不变的，但演化必须留痕、攒批、可追溯。

## 新增类型

1. 进入 `04-processing/pools/other.md`，写明对象、来源、为何现有 15 类都不适用。
2. 攒够 ≥5 个同类对象。
3. Agent 语义评估，写出新类型的判定测试与相邻边界。
4. 同步修改 `01-taxonomy.md`、`01-boundary.md`、`01-sub-types.md`、`02-fields.md`、`02-content-fields.md`。
5. 迁移旧卡并登记到 `04-processing/revision-*/`。

## 新增字段

- 元数据 14 项**永不新增**（硬规则）。
- 类型专有字段进 `04-processing/pools/field-candidates.md`，攒够 ≥5 个对象再转正，同步 `02-content-fields.md`。

## 新增谓词

进 `04-processing/pools/relation-candidates.md`，攒够 ≥5 条用例或跨 3 个来源再评估，
同步 `predicates.yml`（唯一机器事实源）与 `04-relations.md`。**related_to / associated_with 永不转正。**

## 废弃

类型/字段/谓词废弃时标记 `superseded`，保留历史，不删除。
