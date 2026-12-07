# 休眠与复活

结构失去支撑时不删除，进休眠池，可复活。

## 判定休眠

- Topic 的成员 KU 全部 `superseded`；或
- 支撑来源被判不可靠；或
- 研究问题被证伪。

## 操作

1. 节点 frontmatter `status: dormant`，写 `dormant_reason` 与日期。
2. 移入 `04-processing/pools/dormant-structure.md` 登记，原文件保留。
3. `structure_build.py` 在 `_index.json` 中标记但默认不展示。

## 复活

新证据出现时 `status: active`，写 `revived_from` 与依据，登记回 `04-processing/reports/`。
