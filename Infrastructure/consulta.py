class Consulta:
    CREATE_METADATA = '''
              CREATE TABLE IF NOT EXISTS metadata(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    site TEXT,
                    ip TEXT
                )
             '''
    CREATE_EVENTOS = '''
              CREATE TABLE IF NOT EXISTS eventos(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    source TEXT,
                    customer_id TEXT,
                    device_id TEXT,
                    event_type TEXT,
                    occurred_at TEXT DEFAULT (DATE('now')),
                    metric_value INTEGER,
                    metadataId INTEGER,
                    FOREIGN KEY (metadataId) REFERENCES metadata(id)
                )
             '''
    
    INSERT_EVENTO = "INSERT INTO eventos VALUES(NULL,?,?)"

    INSERT_METADATA = "INSERT INTO eventos VALUES(NULL,?,?,?,?,?,?,?)"

    BUSCA_EVENTOS = "SELECT * FROM eventos WHERE customer_id=? AND device_id=? AND event_type=? AND occurred_at > ?"

    BUSCA_EVENTOS_TOTAL = "SELECT * FROM eventos"