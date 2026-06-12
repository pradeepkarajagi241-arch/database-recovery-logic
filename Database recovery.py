import sqlite3

class Recovery:

    def __init__(self, machine_id):
        self.machine_id = machine_id

    def get_last_db_count(self):

        conn = sqlite3.connect("mes.db")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT production_count
            FROM production_log
            WHERE machine_id = ?
            ORDER BY id DESC
            LIMIT 1
        """, (self.machine_id,))

        row = cursor.fetchone()

        conn.close()

        if row:
            return row[0]

        return 0

    def recover_production(self, plc_count):

        db_count = self.get_last_db_count()

        recovered_parts = plc_count - db_count

        return {
            "db_count": db_count,
            "plc_count": plc_count,
            "recovered_parts": recovered_parts
        }   
                    
