import sqlite3
from config import path_db
from db import queries


def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    cursor.execute(queries.create_table)

    print('БД подключена!')

    conn.commit()
    conn.close()


def add_product(name):
    with sqlite3.connect(path_db) as conn:
        cursor = conn.cursor()

        cursor.execute(queries.insert_product, (name, ))

        product_id = cursor.lastrowid

        conn.commit()

    return product_id


def delete_product(product_id):
    with sqlite3.connect(path_db) as conn:
        cursor = conn.cursor()

        cursor.execute(queries.delete_product, (product_id,))

        conn.commit()


def get_products(filter_type='all'):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if filter_type == 'all':
        cursor.execute(queries.select_products)

    elif filter_type == 'completed':
        cursor.execute(queries.select_products_bought)

    elif filter_type == 'uncompleted':
        cursor.execute(queries.select_products_not_bought)

    products = cursor.fetchall()

    conn.close()

    return products


def update_product(product_id, is_bought):
    with sqlite3.connect(path_db) as conn:
        cursor = conn.cursor()

        cursor.execute(
            queries.update_product_status,
            (is_bought, product_id)
        )

        conn.commit()