# print('Hello world')

import flet as ft 



def main(page: ft.Page):
    page.title = 'Мое первое приложение!'
    page.theme_mode = ft.ThemeMode.LIGHT

    text_hello = ft.Text(value='Hello')
    text_hello.value = "Привет Geeks"

    def on_click_func(_):
        print(name_input.value)
        name_input.label= 'Успешно ✅'
        page.update()
        # pass

    name_input = ft.TextField(label='Введите имя')
    elevated_button = ft.ElevatedButton('send', icon=ft.Icons.SEND, color=ft.Colors.YELLOW, icon_color=ft.Colors.GREEN, on_click=on_click_func)

    # text_button = ft.TextButton(text='send', icon=ft.Icons.SEND, icon_color=ft.Colors.GREEN)
    # icon_button = ft.IconButton(icon=ft.Icons.SEND, icon_color=ft.Colors.RED)



    page.add(text_hello, elevated_button, name_input)



# ft.app(main)
ft.app(main, view=ft.AppView.WEB_BROWSER)
