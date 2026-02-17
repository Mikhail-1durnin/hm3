import flet as ft
from datetime import datetime

def main_page(page: ft.Page):
    page.title = 'Мое первое приложение!'
    page.theme_mode = ft.ThemeMode.LIGHT

    text_hello = ft.Text('Hello world')

    greeting_history = []
    history_text = ft.Text(value='Истори приветствий:')

    def on_button_click(_):
        name = name_input.value

        if name:
            now = datetime.now()
            time_str = now.strftime("%Y:%m:%D - %H:%M:%S")

            message = f"{time_str} - Привет, {name}!"

            text_hello.color = None
            text_hello.value = message
            name_input.value = None

            greeting_history.append(message)

            history_text.value = "История приветствий:\n" + "\n".join(greeting_history)
        else:
            text_hello.value = 'Введите корректное имя!'
            text_hello.color = ft.Colors.RED

    elevated_button = ft.ElevatedButton('send', icon=ft.Icons.SEND,
                                        color=ft.Colors.GREEN, icon_color=ft.Colors.ORANGE,
                                        on_click=on_button_click)
    
    elevated_button.icon = ft.Icons.ADD

    name_input = ft.TextField(label='Введите имя', on_submit=on_button_click, expand=True)


    def theme_change(_):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
        else:
            page.theme_mode = ft.ThemeMode.DARK


    theme_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_6, on_click=theme_change)

    def clear_history(_):
        greeting_history.clear()
        print(greeting_history)

    clear_all_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history)

    def sort_history(_):
        greeting_history.sort(key=str.lower)
        print(greeting_history)

    sort_button = ft.ElevatedButton('Сортировать', icon=ft.Icons.SORT, on_click=sort_history)

    main_buttons = ft.Row([name_input, elevated_button, theme_button, clear_all_button, sort_button])

    page.update()

    page.add(text_hello, main_buttons, history_text)

ft.run(main_page)
