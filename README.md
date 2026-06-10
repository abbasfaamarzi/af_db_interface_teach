# af_db_interface_teach

Excel export and versioned JSON for SQLite databases.  
Combines `af_db_teach` (ORM) and `af_json_teach` (versioned export) to provide:

- Automatic Excel export with change detection (via hash)
- Version tracking of database snapshots
- All features of both parent packages

## Installation

```bash
pip install af_db_interface_teach