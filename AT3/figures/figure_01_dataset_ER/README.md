# Figure 01 — Dataset ER Diagram

Entity-relationship diagram of the AT3 dataset (`assignment/AT3/data/*.csv`),
showing all 14 tables and the inferred foreign-key relationships.

## Files

- `schema.mmd` — Mermaid source (ER diagram, ELK layout)
- `schema.png` — rendered PNG (used as the figure)
- `schema.pdf` — rendered PDF
- `puppeteer-config.json` — Puppeteer config pointing mermaid-cli at the
  installed `chrome-headless-shell` (needed on WSL/Linux where Chrome isn't
  auto-discovered)

## Reading the diagram (crow's-foot notation)

Each symbol next to an entity describes *that entity's* participation in the
relationship:

| Symbol | Meaning           |
| ------ | ----------------- |
| `\|\|` | one and only one  |
| `\|o` | zero or one       |
| `}o`   | zero or many      |
| `}\|` | one or many       |

Example: `person \|\|--o{ store : "sales_person_id"` means
*each store has exactly one person as its sales rep; each person can be the
sales rep for zero-or-many stores.* The label is the FK column.

Note: Mermaid's ER parser allows only one key marker per attribute, so
composite PK/FK columns (e.g. `sales_order_detail.sales_order_id`,
`product_cost_history.product_id`, `special_offer_product.*`) are shown as
`PK` only — their FK role is conveyed by the relationship arrows.

## Prerequisites (one-time setup)

The diagram is rendered with `@mermaid-js/mermaid-cli` (`mmdc`), which uses
Puppeteer + headless Chrome under the hood.

```bash
# Install a headless Chrome for Puppeteer (~150 MB, cached in ~/.cache/puppeteer)
npx -y puppeteer browsers install chrome-headless-shell
```

After install, note the actual install path printed by the command and make
sure it matches `executablePath` in `puppeteer-config.json`. The current
config points at:

```
/home/coezbek/.cache/puppeteer/chrome-headless-shell/linux-148.0.7778.167/chrome-headless-shell-linux64/chrome-headless-shell
```

Update the path if your Chrome version differs.

## Rebuild the figure

From this directory:

```bash
# PNG (2x scale, white background)
npx -y -p @mermaid-js/mermaid-cli mmdc \
  -i schema.mmd -o schema.png \
  -b white -s 2 \
  -p puppeteer-config.json

# PDF
npx -y -p @mermaid-js/mermaid-cli mmdc \
  -i schema.mmd -o schema.pdf \
  -b white \
  -p puppeteer-config.json
```

## Layout

The Mermaid source begins with:

```
%%{init: {"layout": "elk"}}%%
```

This selects the ELK layout engine, which produced a noticeably tidier
arrangement than Mermaid's default `dagre` for this schema. Remove the
directive to fall back to `dagre`.
