import psycopg2
from datetime import date


#เชื่อมต่อกับฐานข้อมูลบน postgres sql
conn = psycopg2.connect(
    dbname = 'Transport',
    user = 'postgres',
    password = '340611',
    host = '127.0.0.1',
    port = '5432',
)

#สร้าง cursor เพื่อใช้ในคำสั่ง SQL
cur = conn.cursor()

#สร้างตาราง
cur.execute("""
    CREATE TABLE IF NOT EXISTS new_expense (
            id SERIAL PRIMARY KEY,
            title VARCHAR(50),
            price NUMERIC,
            others VARCHAR(150),
            datetime DATE);
            """)
conn.commit()

#insert data
cur.execute("INSERT INTO new_expense (title, price, others, datetime) values(%s, %s, %s, %s);",
            ('ค่ารถทัวร์', 50, 'จ่ายเพื่ม', date.today()))

conn.commit()

#ดึงข้อมูลจาก database
cur.execute('SELECT * FROM new_expense;')
rows = cur.fetchall()

for row in rows:
    print('data', row)

#update data
cur.execute('UPDATE new_expense SET price = %s WHERE id = %s ;', (800, 7))
conn.commit()

#เพื่ม column
cur.execute('ALTER TABLE new_expense ADD COLUMN emergency VARCHAR(150);')
conn.commit()
