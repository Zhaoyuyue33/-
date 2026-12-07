# 元数据 14 项

全局统一，任何类型不得新增。**硬规则：元数据只有这 14 项。**

| # | 字段 | 键 | 必填 | 说明 |
|---|---|---|---|---|
| 1 | 标题 | `title` | 是 | `中文名（English name）` |
| 2 | 英文名 | `name_en` | 是 | 拉丁转写；无则 `未载` |
| 3 | 类型 | `type` | 是 | 15 类之一 |
| 4 | 来源 | `sources` | 是 | 每条含 `citation` / `location` / `doc_id` |
| 5 | 创建 | `created` | 是 | ISO 日期 |
| 6 | 更新 | `updated` | 是 | 每次实质更新一行：`date` + `note` |
| 7 | 别名 | `aliases` | 否 | 显示名之外的一切名称形式 |
| 8 | 子类 | `sub_type` | 否 | 受控子类 |
| 9 | 状态 | `status` | 否 | `active` / `superseded` |
| 10 | 争议 | `conflicts` | 否 | 异文与各自依据 |
| 11 | 证据状态 | `evidence_status` | **派生** | 由 `status.py` 写回，禁止手填 |
| 12 | 置信度 | `confidence` | **派生** | 由 `status.py` 写回，禁止手填 |
| 13 | 外部链接 | `links` | 否 | Wikidata / Wikipedia / 权威库 |
| 14 | 所在地 | `location` | 否 | 粗粒度所在地 |

## 前端matter示例

```yaml
---
title: 亨利·福特（Henry Ford）
name_en: Henry Ford
type: person
sub_type: industrialist
role: subject
sources:
  - citation: "《世界设计史》第 17 章，L88–99"
    location: "福特与大规模生产一节"
    doc_id: world-design-history-ch17
created: 2026-11-11
updated:
  - date: 2026-11-11
    note: 建卡；录入生卒、身份与流水线
aliases: [Henry Ford]
status: active
evidence_status: source_backed
confidence: medium
---
```

`evidence_status` / `confidence` 初值可留空，`status.py --fix` 会回写。
