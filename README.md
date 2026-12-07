# KDS · 人文社科知识蒸馏系统

把一本书、一个数据集读成一张张**可追溯的知识卡**，卡与卡之间连关系，关系再聚成主题。

> 规则正文以 `01-rules/` 为准，本文件是导航。
> **铁律：Agent 做语义，脚本做机械。** 脚本不判类型、不判关系方向、不判知识结构。

## 六个工作区

| 目录 | 作用 | 下游读 |
|---|---|---|
| `01-rules/` | 25 个规则文件，静态契约（含 44 谓词 `predicates.yml`） | 约束 |
| `02-sources/` | 来源原文 + `registry.yml`（只追加） | 否 |
| `03-knowledge/` | `units/` 知识卡、`evidence/` 证据、`structure/` 五层结构、派生图谱 | **是** |
| `04-processing/` | 分类账、池、报告、修订批次（追溯用） | 否 |
| `05-scripts/` | 23 个机械脚本（校验、派生、索引、图谱、检查） | — |
| `06-ui-preview/` | 静态可视化原型（快照可能落后） | 否 |

## 快速开始

```bash
pip install -r requirements.txt
# 从零到第一张卡：见 知识蒸馏系统搭建手册.md 第十一章
# 修改任意卡片/证据后：
python 05-scripts/status.py --fix
python 05-scripts/index.py
python 05-scripts/graph.py
python 05-scripts/structure_build.py
python -m unittest discover -s 05-scripts -q
python 05-scripts/check_pipeline.py
python 05-scripts/check_pipeline.py --semantic
```

## 当前种子库（教学闭环示例）

用手册第十五章「亨利·福特」示例搭出一条完整闭环：

- 来源 1 条（`world-design-history-ch17`，含 L88–99 转写与覆盖清单）
- 知识元 2 张：`persons/henry-ford`、`works/model-t`
- 证据 5 条（9 列全备）、陈述判读 5 条（全部 supported）
- 关系 1 条正式边（`creator_of`，经门禁判读放行）
- 结构 4 个节点（Topic / Theme / Dimension / Domain 各一）
- 派生：`units/_index.json`、`structure/_index.json`、`relations.json`、`graph.json`、`graph.html`

**验证状态**：15 个单测通过；`check_pipeline.py` 机械错误 0；`--semantic` 门禁通过；
`verify_fullmd.py` 覆盖疑点 0。所有状态由 `status.py` 派生，无手填。

## 设计约束（摘自手册）

1. 15 类封闭类型，未列出的先进 `04-processing/pools/other.md`。
2. 元数据 14 项，**永不新增**；类型专有信息写内容。
3. 44 个正向谓词，`related_to` / `associated_with` 禁用；domain/range 强制。
4. 有值必有证据；`evidence_status` / `confidence` 由脚本派生，禁止手填。
5. 结构从 KU 涌现（KU→Topic→Theme→Dimension→Domain），不用聚类算法、不写死。
6. 不删除：Other／候选关系／休眠／mention 全部进池，可复活。

## 文件索引

想知道什么 → 读哪个文件，见 `01-rules/README.md` 与手册第十七章。
