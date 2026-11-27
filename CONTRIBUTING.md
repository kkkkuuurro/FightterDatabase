# Contributing to FightterDatabase

1. Open an issue or fork this repository and propose a change to the CSVs.
2. Add a public source link and describe what it confirms. For a correction, keep the existing ID. Add any new athlete or event before referring to its ID in a bout.
3. Run `python3 scripts/validate_catalog.py` from the repository root. The required check runs on GitHub as well.
4. A maintainer reviews the evidence and contribution before merging the pull request into `main`. At least one approving review and a passing catalog check are required.

Contribute information you are entitled to share under [CC BY 4.0](DATA-LICENSE.md). Use published adult competition records. Keep contact information, dates of birth, health records, photos, logos, and unpublished identities out of contributions. If a change involves withholding a profile or removing a previously published record, ask the maintainer to coordinate the removal across downstream copies. Public Git history can retain previous versions.

### CSV conventions

- UTF-8, header row, comma-separated fields, one record per row. Keep rows sorted by ID.
- `ufc` and `bjj` prefixes identify the source collection. The second component is `f` for athletes, `e` for events, or `b` for bouts. IDs are stable once assigned.
- Event dates use `YYYY-MM-DD` in the event's local calendar. `location` is the location described by the source. Use blank fields for unknown values.
- `outcome` is `a`, `b`, `draw`, `no_contest`, or `unknown`. A bracket walkover uses `method=no_show`. `stage` describes a bracket stage. `end_round` is the actual round in a timed bout. `card_order` is optional and starts with 1.
- Link to evidence in `source_url`. The validator checks links syntactically without contacting a contributor's URL.
