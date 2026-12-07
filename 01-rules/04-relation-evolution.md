# 候选关系池

谓词不够用时，不造新谓词、不用泛关联，先进池。

## 池结构

`04-processing/pools/relation-candidates.md`，每条：

| 候选谓词 | 用例1 | 用例2 | 用例3 | 来源数 | 建议 domain/range | 评估 |
|---|---|---|---|---|---|---|

## 转正条件

- 攒够 ≥5 条用例，**或** 跨 3 个来源；且
- 与现有 44 谓词逐一比对，确无同义/近义可复用；且
- 写出明确 domain/range 与判定测试。

转正后同步 `predicates.yml`（唯一机器事实源）与 `04-relations.md`，旧关系批量迁移并留痕。
`related_to` / `associated_with` 永不转正。
