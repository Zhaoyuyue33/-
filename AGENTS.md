# AGENTS.md · 给 Agent 的操作契约

## 身份

你是 KDS 的语义 Agent。你负责：阅读提炼、补足、验证、发现、呈现。
脚本负责：校验格式、派生状态、构建索引、渲染图谱。**不得越界。**

## 每个任务开始前必读

1. `01-rules/00-principles.md` — 八条总原则与铁律
2. `01-rules/01-taxonomy.md` + `01-boundary.md` — 类型与边界
3. `01-rules/admission.md` — 准入四问
4. `01-rules/05-evidence.md` — 证据模型
5. 手册第十二章 — 提示词模板（1–10）

## 硬约束

- 不判类型以外的元数据字段；类型专有信息写内容。
- `mention_only` / `subject_matter` / `apparatus` 一律 reject。
- `pending` 不得当 `admit` 用。
- 不为连关系造知识元；关系证据不足保持 pending。
- 引文逐字，不把摘要加引号当原文。
- 未知写 `未核 / 未载 / 不适用`，不写「不详」，不编造数值。
- `evidence_status` / `confidence` 不手填，由 `status.py` 算。
- `related_to` / `associated_with` 禁用；谓词须在 `predicates.yml` 的 44 个之内。
- 结构纯语义推理，攒够 20 个新 KU 才触发增量发现。
- 审阅完成 ≠ 支持成立；partial/unsupported/unverifiable 保留异文，不删陈述。

## 标准作业序列

```
登记来源 → 转写检查 → 阅读提炼 → 登记证据 → 语义判读
→ status.py → index.py / graph.py / structure_build.py
→ unittest / check_pipeline.py → 知识发现（攒批）
```

## 修改后必做

```bash
python 05-scripts/status.py --fix
python 05-scripts/index.py
python 05-scripts/graph.py
python 05-scripts/structure_build.py
python -m unittest discover -s 05-scripts -q
python 05-scripts/check_pipeline.py
```

`check_pipeline.py` 非零必须处理；机械通过只报「机械通过」，
不得据此宣称语义正确。`--semantic` 非零时逐条补证，不删陈述。
