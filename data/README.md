# External test data

The source project references external MES test artifacts that are not committed because they may contain internal business data and large binary backups.

Prepare your own files under directories such as:

```text
data/
├── EngineeringManagement/   # project imports, upgrades, backups and restore fixtures
├── ProductManagement/       # product import spreadsheets
└── BOM/                     # BOM, routing, formula and work-section spreadsheets
```

Review each YAML case containing a `files` field and update the referenced path before running import, upgrade, backup or restore tests.
