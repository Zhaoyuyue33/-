# 证据 9 列

```
| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
```

| 字段 | 要求 |
|---|---|
| `evidence_id` | 全局唯一，格式 `evd-<slug>-<NNN>` |
| `ku_id` | 卡片相对路径，如 `units/persons/henry-ford` |
| `field` | 对应的卡片字段名 |
| `source_id` | **精确等于**卡 `sources[].doc_id` |
| `source_span` | 可回访粒度：章/印刷页/行段，或网页小节 + 访问日期 |
| `original_quote` | **原书来源必填逐字**；外部网页按需摘引，不反译 |
| `claim_scope` | 五级之一，见 `05-claim-scope.md` |
| `independence_group` | 见 `05-independence.md` |
| `accessed_date` | 外部来源必填 ISO 日期；原书填 `—` |

## 判读文件

`_review.yml` 每条证据映射 `claim_ids / stance / support_review / reviewed / review_method / note`。
`_claim_reviews.jsonl` 每条陈述映射 `claim_id / ku_id / field / claim / outcome / source_reviews`。
