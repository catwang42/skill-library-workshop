# Curated Mart Schemas (demo excerpt)

## mart.bookings_daily
| Column | Type | Notes |
|---|---|---|
| date_key | DATE | Partition column, local market time |
| market | STRING | e.g. SG, ID, MY, TH, PH, VN |
| booking_id | STRING | Deduplicated |
| status | STRING | CREATED / COMPLETED / CANCELLED |
| service | STRING | rides / food / mart / express |

## mart.payments_daily
| Column | Type | Notes |
|---|---|---|
| date_key | DATE | Partition column |
| market | STRING | |
| amount_minor | INT64 | Minor units (cents); divide by 100 |
| currency | STRING | ISO 4217 |
| type | STRING | CHARGE / REFUND |
