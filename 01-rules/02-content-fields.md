# 十五类内容字段

内容字段随类型走，不进元数据。字段跟着知识走，不跟着模板走；**有内容才写**，无支撑的字段整段不出现，
禁止写「待补」「None」「不详」。

| `person` | 人物 | 见 `02-content-fields.md` |
| `family` | 家族 | 见 `02-content-fields.md` |
| `institution` | 机构 | 见 `02-content-fields.md` |
| `political_entity` | 政治主体 | 见 `02-content-fields.md` |
| `civilization` | 文明 | 见 `02-content-fields.md` |
| `culture` | 文化 | 见 `02-content-fields.md` |
| `place` | 地点 | 见 `02-content-fields.md` |
| `building` | 建筑 | 见 `02-content-fields.md` |
| `work` | 作品 | 见 `02-content-fields.md` |
| `publication` | 出版物 | 见 `02-content-fields.md` |
| `archive` | 档案 | 见 `02-content-fields.md` |
| `term` | 术语 | 见 `02-content-fields.md` |
| `concept` | 观念 | 见 `02-content-fields.md` |
| `event` | 事件 | 见 `02-content-fields.md` |
| `procedure` | 工序 | 见 `02-content-fields.md` |

## 通用内容五节

1. `## 描述` — 中英双语，语义对应
2. `## 知识主体` — 单值用散文，多条目用表格
3. `## 来源语境` — 本来源的语境、条件、例外
4. `## 评价与争议` — 可选，无则整节省略
5. `## 关系` — 按宾语类型分组，链接到对方卡（不进知识主体）

## 类型专有字段示例

| 类型 | 核心字段 |
|---|---|
| `person` | 生卒、出生地、国籍、身份标签、履历、主要贡献 |
| `institution` | 机构性质、成立、终止、职能、沿革 |
| `work` | 媒介、材质、技法、尺寸、创作时间、存世状态 |
| `term` | 定义、适用范围、释义来源、历史用法、辨析 |
| `concept` | 内涵主张、构成术语、语境、演变、影响 |

## 移出内容的字段

姓名形式 → 元数据；亲缘/师承/委托/作品 → 关系层；类型专有身份 → `sub_type`。
