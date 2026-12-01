import sqlite3
DB_NAME = 'uns.db'

def connect_db():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS UNS(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        region TEXT NOT NULL,
        un TEXT NOT NULL,
        rating INTEGER DEFAULT 0,
        Ft TEXT NOT NULL
    )""")

    # 현재 테이블의 컬럼 확인
    cursor.execute("PRAGMA table_info(UNS)")
    columns = [row[1] for row in cursor.fetchall()]

    print("현재 UNS 테이블 컬럼:", columns)

    # address 컬럼이 없다면 추가
    if "address" not in columns:
        cursor.execute(
            "ALTER TABLE UNS ADD COLUMN address TEXT"
        )
        print("address 컬럼 추가 완료")

    # Ft 컬럼이 없다면 추가
    if "Ft" not in columns:
        cursor.execute(
            "ALTER TABLE UNS ADD COLUMN Ft TEXT"
        )
        print("Ft 컬럼 추가 완료")

    conn.commit()
    conn.close()
  
    

def add_university(region, un, rating, address, Ft):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""INSERT INTO UNS (region, un, rating, address, Ft) 
    VALUES (?, ?, ?, ?, ?)
    """, (region, un, rating, address, Ft))

    conn.commit()
    conn.close()

def get_all_uns():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, region, un, rating, address, Ft
    FROM UNS
    ORDER BY id
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows
# create_table()
# add_book('어린왕자', '생택쥐페리')
# add_book('데미안', '헤르만헤세')
# print(get_all_books())

def update_rating(id, rating):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""UPDATE uns SET rating = ? WHERE id = ?
    """,(rating, id))

    conn.commit()
    changed = cursor.rowcount
    conn.close()
    return changed

# print(update_rating(1, 4))
# print(get_all_books())


def delete_university(id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""DELETE FROM uns WHERE id = ?
    """,(id,))

    conn.commit()
    changed = cursor.rowcount
    conn.close()
    return changed

def search_uns(keyword):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""SELECT id, region, un, rating, address, Ft 
    FROM uns 
    WHERE title LIKE ? 
    ORDER BY id
    """, (f"%{keyword}%",))

    rows = cursor.fetchall()
    conn.close()
    return rows