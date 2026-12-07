# claim_scope 五级

| 级别 | 能证明什么 | 上限影响 |
|---|---|---|
| `entity_identity_only` | 只证明对象存在/身份 | 只能支撑身份陈述 |
| `basic_fact` | 一个基本事实（生卒、地点） | 可支撑事实陈述 |
| `bibliographic_fact` | 书目信息 | 不参与核验 |
| `source_claim` | 来源里这样说了 | 表述为「据 X，……」 |
| `interpretive_claim` | 解释性主张 | 须显式论证 |

## 越级禁止

单源一律封顶 `source_backed`，不因 `interpretive_claim` 自动升级。
`source_claim` 不得写成无主语的客观事实。判读时逐字读原文，不因关键词命中自动判支持。
