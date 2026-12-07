# 关系与谓词

关系**不进内容**，必须单独一层。全库 44 个正向谓词，唯一机器事实源是 `predicates.yml`。

## 写法

```markdown
## 关系

**与人物**
- 父亲：[Maffeo Barberini](../persons/maffeo-barberini.md)。[S1，p.10]

**与作品**
- 创作者：[《圣马太蒙召》](../works/calling-of-saint-matthew.md)。1599–1600。[S1，p.22]
```

规则：每条一行；谓词受控；链接指向对方卡；**双向都写**；机器去重存一条边。

## domain/range 是强制表

`member_of` 只允许 `person → family|institution`；不符的关系不建。
禁止泛关联：`related_to`、`associated_with` 一律禁止。

## 关系门禁

正式边必须经 `03-knowledge/evidence/_relation_reviews.jsonl` 显式判读放行：

- `verdict: supported` + `reviewed: true` + 方法/依据/理由；
- 断言指纹匹配（改内容或来源即失效）；
- 证据不足保持 `pending`，不因带引注自动转正。

`graph.py` 只导出通过门禁的边；未放行边保留在图谱数据的 `pending` 段，不画入正式图。
