# Products

Audience products of the hive: `weekly/`, `monthly/` and `adhoc/`. Each product is a Markdown file (plus attachments such as `.pptx`) whose front-matter is valid against `schemas/product.schema.json`.

- **Name:** `products/<cadence>/<YYYY-MM-DD>-<slug>.md`.
- **Read before produce:** `reused:` lists the canonical objects and earlier products the run drew on. An empty list is allowed only for a first edition and produces a validator warning.
- **Write back:** `knowledge_updates:` lists the intake drafts the run proposed.
- **Status:** `draft` → `challenged` (challenger reviewed) → `approved` (a person set `approved_by`) → `published`. The validator refuses `approved` or `published` without a human in `approved_by`.
- **Archive:** earlier editions produced outside the hive can be added under `products/<cadence>/` with `produced_by.bee: archive` to seed continuity.
