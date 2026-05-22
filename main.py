import flet as ft
from db import main_db


def main_page(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.LIGHT

    product_input = ft.TextField(label="Введите продукт")

    product_list = ft.Column()

    filter_type = "all"

    def toggle_product(product_id, is_bought):
        main_db.update_product(
            product_id=product_id,
            is_bought=int(is_bought)
        )

        load_products()
        page.update()

    def load_products():
        product_list.controls.clear()

        products = main_db.get_products(filter_type)

        for product in products:
            product_id = product[0]
            product_name = product[1]
            is_bought = product[2]

            def delete_product_handler(e, id=product_id):
                main_db.delete_product(product_id=id)

                load_products()
                page.update()

            checkbox = ft.Checkbox(
                value=bool(is_bought),
                on_change=lambda e, id=product_id:
                toggle_product(id, e.control.value)
            )

            row = ft.Row(
                [
                    checkbox,

                    ft.Text(product_name),

                    ft.IconButton(
                        icon=ft.Icons.DELETE,
                        on_click=delete_product_handler,
                        icon_color=ft.Colors.RED
                    )
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            )

            product_list.controls.append(row)

    
    def change_filter(new_filter):
        nonlocal filter_type
        filter_type = new_filter

        load_products()
        page.update()

    def add_product(e):
        if product_input.value:
            main_db.add_product(name=product_input.value)

            product_input.value = ""

            load_products()
            page.update()

    filter_buttons = ft.Row(
        [
            ft.ElevatedButton(
                "Все",
                on_click=lambda e: change_filter("all")
            ),
            ft.ElevatedButton(
                "Не куплено",
                on_click=lambda e: change_filter("uncompleted")
            ),
            ft.ElevatedButton(
                "Куплено ✅",
                on_click=lambda e: change_filter("completed")
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_AROUND
    )

    add_button = ft.ElevatedButton(
        "Добавить",
        icon=ft.Icons.ADD,
        on_click=add_product
    )

    load_products()

    page.add(
        product_input,
        add_button,
        filter_buttons,
        product_list
    )


if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main_page)