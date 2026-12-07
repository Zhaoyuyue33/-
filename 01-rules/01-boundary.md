# 边界判定树

相邻类型之间用一个判定问题切开。遇到边界时，**从上到下**问，第一个「是」即为结论。

| 相邻对 | 判定问题 | 是 → | 否 → |
|---|---|---|---|
| term / concept | 能否用一句话下定义并指向一个具体词？ | term | concept |
| concept / culture | 是否需要一个以上术语才说得清，且无固定组织边界？ | concept | culture |
| procedure / event | 是否可重复、有角色与步骤？ | procedure | event |
| event / process | 是否有一次性起止时间？ | event | procedure |
| family / institution | 成员资格由亲缘还是章程维系？ | family | institution |
| institution / political_entity | 是否行使立法/征税/司法/外交/强制？ | political_entity | institution |
| political_entity / civilization | 是否是已进入国家阶段的最大社会文化单位？ | civilization | political_entity |
| place / building | 是否是被建造、不可移动、可进入的？ | building | place |
| building / work | 是否可移动？ | work | building |
| work / publication | 是否经刊行并具书目身份？ | publication | work |
| publication / archive | 是否已刊？ | publication | archive |
| work / term | 指的是一件造物还是一个词？ | work | term |
| person / family | 是单个自然人还是亲缘群体？ | person | family |

## 越界处理

判定不能收敛时，不建卡，写入 `04-processing/pools/other.md`，附两种备选类型与各自理由，
攒够同类对象再触发类型演化（`01-evolution.md`）。**不得为单个案例新增类型。**
