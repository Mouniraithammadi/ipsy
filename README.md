# IPSY Product and Reviewer Data

Python scripts for enriching product and reviewer records in BigQuery. One path looks up current product prices. Another collects profile attributes for user IDs already in the dataset.

## Code map

- [querys.py](querys.py) contains the BigQuery client, ID queries, and user insert logic.
- [set_price.py](set_price.py) requests a product by UUID and reads `current_price`.
- [set_users_info.py](set_users_info.py) combines Selenium and HTTP requests to retrieve profile information.
- [js](js/) contains browser-side extraction helpers.

## Testing changes

Use a separate Google Cloud test project and point the SQL at a disposable dataset before running any module. The scripts reference specific table names and a local credentials file. Supply your own credentials outside the repository.

For a first check, use one permitted product UUID and compare its returned price with the source response. Test user processing separately with synthetic records. Avoid writing example records into live tables.

## Trace a record

| Starting point | What to check |
| --- | --- |
| `getProductIds()` in [querys.py](querys.py) | Select a product UUID and compare the returned `current_price` with the source listing. |
| `getUsersIds()` in [querys.py](querys.py) | Check that the profile fetched by [set_users_info.py](set_users_info.py) belongs to the selected user. |
| `insertUser(data)` | Inspect the target dataset and confirm the row count after a single test insert. |

Keep missing prices separate from zero prices. A missing value can indicate an incomplete response or a changed API field.

---

**Topics** · [python](https://github.com/topics/python) · [bigquery](https://github.com/topics/bigquery) · [data-enrichment](https://github.com/topics/data-enrichment) · [selenium](https://github.com/topics/selenium) · [data-engineering](https://github.com/topics/data-engineering)
