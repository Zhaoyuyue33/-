# 05-scripts

23 个机械脚本。铁律：脚本只校验、汇总、派生、渲染，不判语义。

| 脚本 | 用途 |
|---|---|
| `validate.py` | 卡片格式、枚举、domain/range、来源字段 |
| `status.py` | 状态派生（默认报告，`--fix` 回写，`--check` 校验） |
| `index.py` | 生成 `units/_index.json` |
| `graph.py` | 关系规范化去重 → `relations.json` / `graph.json` / `graph.html` |
| `structure_build.py` | 生成 `structure/_index.json` |
| `check_pipeline.py` | 统一只读检查（`--semantic` / `--transcription`） |
| `semantic_review.py` | 审阅覆盖与失效判读 |
| `verify_fullmd.py` | 转写覆盖 + 收尾疑点 |
| `fetch_wiki_full.py` / `extract_wiki_literature.py` / `apply_research_literature.py` | 外部补足 |
| `migrate_s1_evidence.py` / `refill_original_quote.py` | 证据登记辅助（只导出，不自动补写） |
| `evidence_utils.py` / `relation_rules.py` / `source_registry.py` / `relation_gate.py` | 共享库 |
| `test_*.py` × 6 | 单元测试 |

命令均从仓库根目录运行。
