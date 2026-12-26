# SaaS pricing and portability data

The November 2026 edition of SaaS Price Watch contains 11 verified changes to regular plan prices at four vendors. We could read 459 pricing pages in both months and flagged 114 pages for review. The CSV contains only changes found in the October and November captures and confirmed against the vendor's live pricing page. It does not cover the whole SaaS market or count changes that the two captures missed.

The November 2026 edition is archived on Zenodo: [doi.org/10.5281/zenodo.24415442](https://doi.org/10.5281/zenodo.24415442).

The capture times give the dates we observed the prices. They do not establish the effective date of a change. Each row compares the same plan, currency and billing basis. Introductory offers are excluded. Rows are ordered by absolute percentage change.

[Source report and method](https://aibuildermarketplace.com/pricewatch/changes-2026-11/), accessed 21 November 2026.

## Recalculate the price changes

Run `python3 recalculate.py` with Python 3. The script reads the bundled CSV, prints each recalculated percentage and exits with an error if a value differs from the reported percentage.

## What plans include: December 2026

`usage-changes-2026-12.csv` records changes in what a plan includes, such as credits, seats, storage and trial terms: 22 changes at 21 tools. Eight plans include less for the same price, nine include more, and five changed both price and contents. Every row links to the archived page, so you can check the earlier value yourself.

Archived on Zenodo: [doi.org/10.5281/zenodo.25659236](https://doi.org/10.5281/zenodo.25659236). Method and notes: [Usage Watch](https://aibuildermarketplace.com/usage-watch/), read 26 December 2026.

## SaaS data portability

The companion dataset is *Report 08: can you get your data out of a SaaS tool?*, edition 2026-11-19. The version DOI gives access to its data and documentation. [Zenodo dataset](https://doi.org/10.5281/zenodo.24387818), accessed 21 November 2026.

## Files

- `price-changes-2026-11.csv` is the source report's CSV, in UTF-8. Quoted evidence fields can span several lines.
- `usage-changes-2026-12.csv` is the Usage Watch CSV of December 2026, in UTF-8.
- `CITATION.cff` contains citation details for the pricing data and the DOI of the portability study.
- `LICENSE` contains the CC BY 4.0 legal text.

## CSV columns

| Column | Meaning |
|---|---|
| `tool` | Vendor or product as named in the report. |
| `plan` | Plan whose regular price changed. |
| `basis` | Billing interval and unit, including region or team size where stated. A monthly per-seat amount billed annually is a monthly equivalent. |
| `currency` | Currency code for both amounts. |
| `old_amount` | Regular price in the October capture, on the stated basis. |
| `new_amount` | Regular price in the November capture, on the same basis. |
| `change_pct` | Signed change in percent, computed as 100 × (new − old) / old and shown to two decimal places. |
| `old_captured_utc` | October snapshot timestamp in UTC. |
| `new_captured_utc` | November snapshot timestamp in UTC. |
| `pricing_url` | Vendor pricing page used as the source. |
| `old_quote` | Pricing excerpt supporting the October amount. |
| `new_quote` | Pricing excerpt supporting the November amount. |
| `live_checked_utc` | UTC timestamp of the live check of the new amount. |
| `second_evidence` | Reference to another source corroborating the old amount, such as an archived vendor page or an earlier local snapshot. |

## Licence and citation

The data and original text are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Short vendor quotations are included as evidence and remain the vendors' material.

Credit AIBuilder Marketplace Research. The source report's citation is AIBuilder Marketplace, “SaaS price changes: November 2026,” SaaS Price Watch. Include the [report URL](https://aibuildermarketplace.com/pricewatch/changes-2026-11/) and, for individual prices, the plan, billing basis and observation dates.
