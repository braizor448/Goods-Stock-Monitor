import sqlite3
from pathlib import Path
from apscheduler.schedulers.background import BackgroundScheduler
# 数据库文件的位置
DB_PATH = Path(__file__).parent / "data" / "products.db"


# 创建数据库和商品表
def init_db():
    DB_PATH.parent.mkdir(exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                url TEXT NOT NULL,
                status TEXT DEFAULT 'UNKNOWN',
                is_active INTEGER DEFAULT 1,
                last_checked TIMESTAMP,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


# 添加商品
def add_product(name, url):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO products (name, url) VALUES (?, ?)",
            (name, url)
        )


# 获取所有商品
def get_products():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT * FROM products ORDER BY id DESC"
        ).fetchall()

        return [dict(row) for row in rows]


# 删除商品
def delete_product(product_id):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "DELETE FROM products WHERE id = ?",
            (product_id,)
        )
        
def update_product_status(product_id, status):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            UPDATE products
            SET status = ?, last_checked = datetime('now', 'localtime')
            WHERE id = ?
            """,
            (status, product_id)
        )

def update_product_active(product_id, is_active):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            UPDATE products
            SET is_active = ?
            WHERE id = ?
            """,
            (is_active, product_id)
        )
