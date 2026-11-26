# Template: Hexagonal (ports & adapters)

Use when the **domain** must stay free of FastAPI / SQLAlchemy, or when you have multiple entrypoints (HTTP + workers).

```
hexagonal-api/
  app/
    domain/note.py          # entities + rules
    ports/note_store.py     # Protocol (port)
    use_cases/create_note.py
    adapters/
      memory_note_store.py  # driven adapter
      http_api.py           # driving adapter
    main.py
```

## Dependency rule

- Domain & use cases depend on **ports** only
- Adapters implement ports and call use cases
- Frameworks never leak into `domain/`