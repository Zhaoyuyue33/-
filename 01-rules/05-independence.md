# 独立性分组

| 分组 | 成员 |
|---|---|
| `wikimedia` | Wikipedia、Wikidata（互相派生，不算独立） |
| `book_<doc_id>` | 某本原书（同书不同章节同组） |
| `authority_record` | 权威规范档（GND、DBI、BnF） |
| `scholarly_independent` | 独立学术著作 |
| `archive_original` | 档案原件 |
| `independent_web` | 独立非学术网页 |

## 判定

- 同组不算独立第二来源。
- 分组不同**也不自动**证明独立，须 `independence_reviewed: true` + 具体依据。
- Wikipedia 与 Wikidata 同属 `wikimedia`，永远只算一票。
