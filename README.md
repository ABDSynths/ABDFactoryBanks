# ABDFactoryBanks

Repositorio ligero de semillas oficiales curadas (`< 2 MB` en `light/`) y catálogo maestro `SHA-256` (`factory_banks_catalog.json`) para hidratar `<SuiteWorkspaceRoot>/ABDSynths/<Modelo>/Banks/Factory/` (`WORKING FOLDER`).

- **Nivel 1 (`light/`):** semillas curadas `< 2 MB` versionadas directamente en Git para arranque rápido sin descargas.
- **Nivel 2 (`heavy`):** bancos `>= 2 MB` (romplers PCM y futuros samplers de GB) indexados por `SHA-256` y URL de artefacto; se hidratan bajo demanda en `WORKING FOLDER` sin contaminar el historial Git de código.
- **Nivel 3 (`local_only`):** grabaciones del hardware original o ROMs no redistribuibles (`redistributable: false`). Viven solo en `WORKING FOLDER` y el catálogo registra únicamente sus metadatos (`SHA-256`, tamaño y `origin`).
- **Factoría de bancos (`factory_tools/`):** scripts Python de generación, normalización y auditoría `.abdbank` usando `WORKING FOLDER/_pending/` para staging.

Uso desde `ABDShared`:

```powershell
node Scripts/abd-tools.mjs banks:hydrate
node Scripts/abd-tools.mjs banks:hydrate --check
```
