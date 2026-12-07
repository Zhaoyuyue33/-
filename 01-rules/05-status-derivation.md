# 状态派生

```
逐陈述 claim → 证据 → 字段状态 → 整卡取最低
```

| 条件 | evidence_status |
|---|---|
| 缺证据／支持待核／仅模型推断 | `unverified` |
| 有可回访来源，支持关系已显式核准，无独立印证 | `source_backed` |
| 同一陈述有 ≥2 个独立分组支持，无未决冲突 | `partially_verified` |
| 完整独立核实 | `externally_verified`（**仅人工**，脚本不自动赋值） |

## confidence

- 有缺口 → `low`
- 全有支持但仍有单源 → `medium`
- 全部独立印证且无冲突 → `high`

## 算法（status.py）

1. 读 `_claim_reviews.jsonl`，按 `ku_id` 聚合陈述。
2. 每条陈述：`outcome != supported` → unverified；supported 且独立分组数 ≥2 → partially_verified；否则 source_backed。
3. 整卡 `evidence_status` 取所有陈述状态的最低值（unverified < source_backed < partially_verified < externally_verified）。
4. 有 unverified → low；全 source_backed → medium；全 partially_verified 及以上 → high。
5. `externally_verified` 只能人工写入，脚本保留该值不覆盖。

**书目型字段不参与派生。** 状态差异默认只报告，`--fix` 才回写；`--check` 不一致返回非零。
