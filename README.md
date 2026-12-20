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
