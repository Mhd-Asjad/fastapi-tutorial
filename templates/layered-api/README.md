# Template: Layered API

Copy this folder when you want a **routes → services → repositories** backend.

```
layered-api/
  app/
    main.py
    core/config.py
    api/routes/items.py
    schemas/items.py
    services/items.py
    repositories/items.py
```

## Dependency rule

- `api` may import `services` and `schemas`
- `services` may import `repositories` and `schemas`
- `repositories` must not import FastAPI

## When to use

Default choice for CRUD products, internal tools, and most startup APIs.
