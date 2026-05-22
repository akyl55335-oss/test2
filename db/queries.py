create_table = '''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    is_bought INTEGER DEFAULT 0
)
'''

insert_product = 'INSERT INTO products (name) VALUES (?)'


select_products = """
SELECT id, name, is_bought FROM products
"""


select_products_bought = """
SELECT id, name, is_bought FROM products
WHERE is_bought = 1
"""


select_products_not_bought = """
SELECT id, name, is_bought FROM products
WHERE is_bought = 0
"""

update_product_status = """
UPDATE products
SET is_bought = ?
WHERE id = ?
"""

delete_product = """
DELETE FROM products
WHERE id = ?
"""