# 受控子类

`sub_type` 是封闭枚举：**未列出的值一律非法**。子类决定字段模板，见 `02-content-fields.md`。
未知对象填 `other` 并在卡片「来源语境」说明，不得自造值。

- `person` → artist, architect, designer, patron, scholar, craftsperson, collector, writer, teacher, industrialist, ruler, religious-figure,其他
- `family` → noble-house, artisan-family, merchant-family, royal-house, other
- `institution` → academy, museum, library, archive, university, school, religious-order, confraternity, society, club, publisher, newspaper, firm, bank, research-institute, foundation, salon, other
- `political_entity` → city-state, kingdom, empire, republic, principality, papal-state, colony, other
- `civilization` → bronze-age, classical, medieval, early-modern, modern, other
- `culture` → movement, style, tradition, practice, milieu, other
- `place` → city, region, country, site, district, other
- `building` → church, palace, museum, house, factory, pavilion, bridge, other
- `work` → painting, sculpture, drawing, print, furniture, textile, ceramic, metalwork, photograph, installation, other
- `publication` → book, journal-article, catalogue, manuscript, dictionary, periodical, other
- `archive` → letter, ledger, inventory, contract, account-book, will, other
- `term` → technical-term, proper-name, titled-work, measure, material, other
- `concept` → aesthetic, technique, social-idea, historiographic, religious, other
- `event` → exhibition, battle, council, commission, discovery, publication-event, other
- `procedure` → craft-process, pedagogical-method, business-practice, ritual, other

## 演化

新增子类须先进 `04-processing/pools/subtype-candidates.md`，攒够 ≥5 个同类对象再评估转正。
