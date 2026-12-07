# 十五类知识元

`type` 是封闭枚举，只有以下 15 个合法值。不得新增类型；新对象先进 `04-processing/pools/other.md`。

| # | type | 中文 | 判定测试 |
|---|---|---|---|
| 1 | `person` | 人物 | 可指认到单个自然人，且来源有实质陈述 |
| 2 | `family` | 家族 | 成员资格由血缘／婚姻／收养决定 |
| 3 | `institution` | 机构 | 章程／职务／加入程序维系，不行使公共权力 |
| 4 | `political_entity` | 政治主体 | 可立法／征税／司法／外交／行政强制 |
| 5 | `civilization` | 文明 | 已进入国家阶段的最大社会文化单位 |
| 6 | `culture` | 文化 | 弥散共享的实践／形态／传统／运动 |
| 7 | `place` | 地点 | 可说「在……之内」 |
| 8 | `building` | 建筑 | 被建造、不可移动、可进入 |
| 9 | `work` | 作品 | 被制作、可移动、可观看／触摸 |
| 10 | `publication` | 出版物 | 经刊行、具书目身份 |
| 11 | `archive` | 档案 | 未刊、文献形态 |
| 12 | `term` | 术语 | 可下定义，指向一个具体词 |
| 13 | `concept` | 观念 | 需一个以上术语才能说清的思想整体 |
| 14 | `event` | 事件 | 一次性、有起止时间与参与者 |
| 15 | `procedure` | 工序 | 可重复、有角色与步骤 |

## 判定顺序

```
① 一个词可下定义？              → term
② 多个术语构成的思想整体？        → concept
③ 可重复、有角色步骤的操作？      → procedure
④ 一次性、有起止时间的发生？      → event
⑤ 是集体？
     a. 亲缘维系？              → family
     b. 章程/职务维系？          → institution
     c. 行使公共权力？           → political_entity
     d. 已进入国家阶段的最大单位？→ civilization
     e. 弥散共享的文化形态？      → culture
⑥ 地理实体？                    → place
⑦ 不可移动、可进入的建造物？      → building
⑧ 可移动、可观看的造物？          → work
⑨ 文本？已刊 → publication；未刊 → archive
⑩ 单个自然人？                  → person
```

**①②③④ 先于 ⑤–⑩**：知识种类优先于对象种类。一个「学会」是 institution 而非 concept，
因为成员资格由章程维系；「包豪斯」作为一场运动是 culture，作为学校是 institution——须分别建卡。
