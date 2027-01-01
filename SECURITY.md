# Security policy

## Reporting
Use GitHub private vulnerability reporting on this repository.
Do not open a public issue for a security report.
Do not include exploit details, credentials, or live customer data.

## Supported versions
| Version | Supported |
| --- | --- |
| 0.1.x | yes |

## Secrets
Runtime secrets belong in the host environment. `.env.example` lists keys with empty values.

Do not commit `.env`, `db.sqlite3`, or uploaded `media/`. Enquiry messages and staff accounts are private. Do not publish student phone numbers, CNIC numbers, or identifiable student photos without consent.
