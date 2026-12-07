# 准入四问

建卡前必过。四问全部通过为 `admit`，缺断言或端点但身份未定为 `pending`，角色不可建卡或断言与端点皆无为 `reject`。

| # | 问题 | 通过条件 |
|---|---|---|
| Q1 | 断言问 | 来源作出了超出「名字」的陈述 |
| Q2 | 端点问 | 是某条正式关系不可替代的端点 |
| Q3 | 区分问 | 与既有知识元可明确区分 |
| Q4 | 角色问 | 角色 ∈ {subject, actor, context, source_document} |

## 判定结果

- `admit` → 建卡
- `pending` → 不建卡，进 `04-processing/catalog/pending.md`，附待决项
- `reject` → 记 `04-processing/pools/mentions.md`，不建卡

## 硬约束

- `mention_only` / `subject_matter` / `apparatus` 一律 reject。
- `pending` 是「当前证据不足」，不得当作 admit 使用。
- 不得为连关系而造知识元：关系端点不存在时，关系进候选池，不新建卡片。

每次判定登记到 `04-processing/catalog/<source-id>.md`，格式：`对象 | 消歧 | 角色 | 类型 | Q1-Q4 | 结论 | 理由`。
