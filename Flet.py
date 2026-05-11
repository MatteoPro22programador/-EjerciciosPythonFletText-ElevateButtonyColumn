#calculadora simple ejercico 1

#import flet as ft

# def main(page: ft.Page):
#     num1 = ft.TextField(label="Numero 1")
#     num2 = ft.TextField(label="Numero 2")
#     resultado = ft.Text("")

#     def sumar(e):
#         suma = float(num1.value) + float(num2.value)
#         resultado.value = f"Resultado: {suma}"
#         page.update()

#     boton = ft.ElevatedButton("Sumar", on_click=sumar)

#     page.add(
#         num1,
#         num2,
#         boton,
#         resultado
#     )

# ft.app(target=main)

#ejercicio conversor de unidades ej 2
# import flet as ft

# def main(page: ft.Page):
#     titulo=ft.Text('Pasar de KM a Millas')
#     km = ft.TextField(label="KM")
#     resultado = ft.Text("")

#     def convertir(e):
#         millas = float(km.value) * 0.621371
#         resultado.value = f"{millas} millas"
#         page.update()

#     boton = ft.ElevatedButton("Convertir", on_click=convertir)

#     page.add(
#         titulo,
#         km,
#         boton,
#         resultado
#     )

# ft.app(target=main)


#juego de adivinar el numero ej 3
# import flet as ft
# import random

# def main(page:ft.Page):
#     numero_secreto = random.randint(1, 100)
#     titulo=ft.Text('adivina el numero entre el 1 al 100')
#     num=ft.TextField(label='numero')
#     msg = ft.Text("")

#     def verificar(e):
#         valor = int(num.value)

#         if valor < numero_secreto:
#             msg.value = "El numero es mayor"
#         elif valor > numero_secreto:
#             msg.value = "El numero es menor"
#         else:
#             msg.value = "Correcto"

#         page.update()

#     boton= ft.ElevatedButton("Verificar", on_click=verificar)

#     page.add(
#         titulo
#         ,num,
#         boton
#         ,msg
#     )

# ft.app(target=main)

#lista de tareas

# import flet as ft

# def main(page: ft.Page):
#     titulo=ft.Text('agrega una tarea:')
#     tarea = ft.TextField(label="Nueva tarea")

#     lista_tareas = ft.Column()

#     def agregar_tarea(e):
#         lista_tareas.controls.append(
#             ft.Text(tarea.value)
#         )

#         tarea.value = ""
#         page.update()

#     boton = ft.ElevatedButton("Agregar", on_click=agregar_tarea)

#     page.add(
#         titulo,
#         tarea,
#         boton,
#         lista_tareas
#     )

# ft.app(target=main)