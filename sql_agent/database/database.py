import sqlite3
import csv

class Database:
    def __init__(self, db_name="sql_agent.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()

    def execute_query(self, query):
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_schema(self, table_name):
        self.cursor.execute(f"SELECT sql FROM sqlite_master WHERE type='table' AND name='{table_name}'")
        result = self.cursor.fetchone()
        if result:
            return result[0]
        return None


    def load_csv(self, csv_file):
        with open(csv_file, 'r') as f:
            reader = csv.reader(f)
            header = next(reader)
            table_name = "data"
            header = [h.replace('"', '').strip() for h in header]
            
            self.execute_query(f"DROP TABLE IF EXISTS {table_name}")

            columns = ", ".join([f'"{h}" TEXT' for h in header])
            self.execute_query(f"CREATE TABLE {table_name} ({columns})")

            for row in reader:
                row = [r.replace('"', '').strip() for r in row]
                values = ", ".join([f"'{r}'" for r in row])
                try:
                    self.execute_query(f"INSERT INTO {table_name} VALUES ({values})")
                except sqlite3.OperationalError as e:
                    print(f"Error inserting row: {row}")
                    print(e)

    def __del__(self):
        self.conn.close()
