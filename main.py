import psycopg2
from prettytable import PrettyTable

DB_CONFIG = {
    "host": "localhost",
    "database": "loco_depo",
    "user": "user",
    "password": "password",
    "port": "5432"
}

def start():
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        cur.execute("DROP TABLE IF EXISTS Locomotives CASCADE;")
        cur.execute("CREATE TABLE Locomotives (id TEXT, depo TEXT, year INT);")
        cur.execute("INSERT INTO Locomotives VALUES ('VL10', 'Fastiv', 1985), ('TEP70', 'Kozyatyn', 2005);")
        conn.commit()
        
        print("--- STATUS: SUCCESS ---")
        cur.execute("SELECT * FROM Locomotives")
        table = PrettyTable(['ID', 'Depot', 'Year'])
        for row in cur.fetchall(): table.add_row(row)
        print(table)
        
        cur.close()
        conn.close()
    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == "__main__":
    start()