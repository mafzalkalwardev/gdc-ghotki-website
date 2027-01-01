# Workflow

```mermaid
flowchart TD
  visitor[Visitor opens a public page] --> django[Django college view]
  staff[Staff opens admin] --> admin[Django admin]
  django --> db[(SQLite or PostgreSQL)]
  admin --> db
  db --> template[Server-rendered template]
  template --> html[HTML response]
  visitorForm[Visitor sends enquiry] --> contact[Contact view]
  contact --> limit{Honeypot and rate limit}
  limit -->|accepted| db
  limit -->|rejected| html
  staffUpload[Staff uploads PDF or photo] --> media[media storage]
  media --> html
```
