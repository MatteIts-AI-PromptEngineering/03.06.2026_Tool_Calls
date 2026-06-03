# Ollama Configuration
OLLAMA_HOST = "http://localhost:11434"
CLIENT_MODEL = "gpt-oss:120b-cloud"
TOP_P = 0.2
TEMPERATURE = 0.5

# Sqlite Configuration
SQLITE_DB_NAME = "sales_data"
SQLITE_DB_PATH = f"ws/data/{SQLITE_DB_NAME}.db"

# Pandas Configuration
PD_ENCODING = "latin-1"
PD_CSV_SEP = ","

# WS Configuration
WS_CSV_PATH = f"ws/data/{SQLITE_DB_NAME}_sample.csv"