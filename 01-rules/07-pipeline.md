# 工作流

## 五个语义任务

| 任务 | 做什么 | 触发 |
|---|---|---|
| 阅读提炼 | 切分 → 逐段读 → 消歧 → 判角色/类型/准入 → 建卡或补卡 | 新来源 |
| 补足 | 从来源外补缺口，标 `origin: external` | 有缺口 |
| 验证 | 核对事实、裁决冲突 | 要核对/有冲突 |
| 发现 | KU → Topic → Theme → Dimension → Domain | 攒够 20 个新 KU |
| 呈现 | 查询、图谱、报告 | 按需 |

任务按需触发，不强制走全流程。

## 一次完整流程

```
1. 登记来源        02-sources/registry.yml
2. 检查转写        verify_fullmd.py（覆盖 + 收尾）
3. 阅读提炼        建卡 / 补卡 / 分类账
4. 登记证据        证据表 9 列
5. 语义判读        _review.yml / _claim_reviews.jsonl / _support_bundles.yml
6. 状态派生        status.py（先报告，授权后 --fix）
7. 重建派生        index.py → graph.py → structure_build.py
8. 检查            unittest → check_pipeline.py
9. 知识发现        攒够 20 KU 后，Agent 触发
```

## 修改后必做

```bash
python 05-scripts/status.py
python 05-scripts/index.py
python 05-scripts/graph.py
python 05-scripts/structure_build.py
python -m unittest discover -s 05-scripts -q
python 05-scripts/check_pipeline.py
```

## 调整规则

规则变化 → 同步 README.md、07-pipeline.md、08-quality.md；
类型/谓词新增 → 先进池；卡片废弃 → `superseded` 不删除；结构失支撑 → 休眠不删除。
