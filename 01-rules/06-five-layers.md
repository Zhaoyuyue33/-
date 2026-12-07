# 五层定义细则

## Topic（议题）

围绕一个**可研究问题**的 KU 集合。必须能写出一句研究问题，例如：
「雷圭元的图案学如何通过教学机构传播？」
成员 ≥2，标注每个成员在问题中的角色（证据/行动者/背景）。

## Theme（主题群）

多个 Topic 反复共现形成的稳定问题群。判据：≥2 个 Topic 在 ≥2 个不同来源语境中共同出现。

## Dimension（分析轴）

多个 Theme 共享的分析角度，如「时间轴」「媒介轴」「制度轴」「地域轴」。
一个 Theme 可同时挂多个 Dimension。

## Domain（问题域）

多个 Dimension 围绕的总问题，如「中国现代设计知识的形成机制」。

## 文件约定

每层一个目录（`topics/ themes/ dimensions/ domains/`），每层节点一个 Markdown 文件，
frontmatter 含 `id / title / members / sources / status`。`structure_build.py` 生成 `_index.json`。
