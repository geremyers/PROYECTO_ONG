import flet as ft


def main(page: ft.Page):
    # Configuraciones de la página
    page.title = "Ushuaia ONG"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 0
    page.scroll = ft.ScrollMode.AUTO
    page.theme = ft.Theme(
        font_family="Verdana")
    page.bgcolor = ft.colors.BLUE_GREY_100

    # Fuentes personalizadas
    page.fonts = {
        "Pacifico": "/Pacifico-Regular.ttf",
        "RobotoSlab": "https://github.com/google/fonts/raw/main/apache/robotoslab/RobotoSlab%5Bwght%5D.ttf"
    }

    # Imagenes
    image_files = [
        ("Pequeñospasos.png", "https://www.instagram.com/pequenos_pasos/reel/C7CMjXZruBz/"),
        ("Fundacionnep.png", "http://www.fundacionnep.org.ar/index.html"),
    ]

    # Carrusel de imágenes
    carrusel = ft.Container(
        content=ft.Row(
            controls=[],  # Lista vacía para almacenar las imágenes
            scroll="always",  # Scroll horizontal para el carrusel
            alignment=ft.MainAxisAlignment.CENTER,

        ),
        alignment=ft.alignment.top_center,
        padding=20,
        expand=True,
    )

    # Añadir las imágenes al carrusel utilizando for
    for src, url in image_files:
        imagen = ft.IconButton(
                content=ft.Image(
                    src=src,
                    width=400,
                    height=300,
                ),
                on_click=lambda e, url=url: page.launch_url(url)
            )
        carrusel.content.controls.append(imagen)

    # Función para mostrar el carrusel al hacer clic en "Inicio"
    def view_inicio(e):
        page.clean()
        page.add(titulo, carrusel)
        page.update()

    # Función para mostrar educacion al hacer clic en "Educación"
    def view_educacion(e):
        page.clean()
        page.add(educacion)
        page.update()

    def view_MedioAmbiente(e):
        page.clean()
        page.add(medio_ambiente)
        page.update()

    # Listado de Educacion
    ong_educacion = [
        {
            "nombre": "Pequeños pasos",
            "descripcion": "La ONG Pequeños Pasos es una organización que se centra en brindar ayuda a niños y niñas en condiciones de vulnerabilidad y abandono. Su misión es desarrollar habilidades sociales resilientes en las áreas de educación, salud, nutrición, trabajo e integración.",
            "whatsapp": "https://wa.me/01147354910",  
            "facebook": "https://www.facebook.com/pequenospasosargentina/?locale=es_LA",  
            "instagram": "https://www.instagram.com/pequenos_pasos/?hl=es%20",  
            "pagina_web": "https://pequenospasos.com/"  
        }
    ]

    ong_medioambiente = [
        {
            "nombre": "Pequeños pasos",
            "descripcion": "La ONG Pequeños Pasos es una organización que se centra en brindar ayuda a niños y niñas en condiciones de vulnerabilidad y abandono. Su misión es desarrollar habilidades sociales resilientes en las áreas de educación, salud, nutrición, trabajo e integración.",
            "whatsapp": "https://wa.me/01147354910",  
            "facebook": "https://www.facebook.com/pequenospasosargentina/?locale=es_LA",  
            "instagram": "https://www.instagram.com/pequenos_pasos/?hl=es%20",  
            "pagina_web": "https://pequenospasos.com/"  
        }
    ]

    
    educacion = ft.Container(
        content=ft.ResponsiveRow(
            controls=[],  # Lista vacía para rellenar con tarjetas
            col={"sm": 12, "md": 12, "xl": 12}
        ),
        padding=5,
        margin=25,
        border_radius=15
    )
    medio_ambiente = ft.Container(
        content=ft.ResponsiveRow(
            controls=[],  # Lista vacía para rellenar con tarjetas
            col={"sm": 12, "md": 12, "xl": 12}
        ),
        padding=5,
        margin=25,
        border_radius=15
    )

    # Añadir las tarjetas de ONG utilizando un bucle for
    for ong in ong_educacion:
        # Tarjeta para cada ONG
        tarjeta = ft.Card(
            content=ft.Container(
                content=ft.Column(
                    [
                        ft.ListTile(
                            title=ft.Text(
                                ong["nombre"], color="Black", size=16, weight="bold"),
                            subtitle=ft.Text(
                                ong["descripcion"],
                                text_align="justify", color="Black"
                            ),
                        ),
                        ft.Row(
                            [
                                # Botón para WhatsApp
                                ft.TextButton(
                                    content=ft.Image(
                                        src="whatsapp.png", width=32, height=32, tooltip="WhatsApp"),
                                    on_click=lambda e: page.launch_url(
                                        ong["whatsapp"])
                                ),
                                # Botón para Facebook
                                ft.TextButton(
                                    content=ft.Image(
                                        src="facebook.png", width=32, height=32, tooltip="Facebook"),
                                    on_click=lambda e: page.launch_url(
                                        ong["facebook"])
                                ),
                                # Botón para Instagram
                                ft.TextButton(
                                    content=ft.Image(
                                        src="instagram.png", width=32, height=32, tooltip="Instagram"),
                                    on_click=lambda e: page.launch_url(
                                        ong["instagram"])
                                )
                            ]
                        ),
                        ft.TextButton(
                            "Más información", on_click=lambda e: page.launch_url(ong["pagina_web"]))
                    ]
                ),
                width=400,
                padding=10,
                bgcolor="white",
                border_radius=10
            ),
            col={"sm": 12, "md": 6, "xl": 4}
        )

        # Añadir la tarjeta al contenedor (al ResponsiveRow dentro de "educacion")
        educacion.content.controls.append(tarjeta)


    # AppBar - navegación
    page.appbar = ft.AppBar(
        leading=ft.Container(
            content=ft.CircleAvatar(
                foreground_image_src="https://avatars.githubusercontent.com/u/5041459?s=88&v=4",
            ),
            padding=ft.Padding(left=10, top=0, right=0, bottom=0)
        ),
        leading_width=50,
        title=ft.Text("Ushuaia ONG", color=ft.colors.BLACK,
                      font_family="Verdana", text_align="start"),
        center_title=False,
        bgcolor=ft.colors.BLUE_GREY,
        actions=[
            ft.PopupMenuButton(
                items=[
                    ft.PopupMenuItem(text="Inicio", on_click=view_inicio),
                    ft.PopupMenuItem(),  # divisor
                    ft.PopupMenuItem(text="Educación",
                                     on_click=view_educacion),
                     ft.PopupMenuItem(text="Medio  Ambiente",
                                     on_click=view_MedioAmbiente),
                ]
            ),
        ],
    )

    titulo = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "Últimos trabajos realizados",
                    size=40,
                    font_family="Pacifico",
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER,
                    color=ft.colors.BLACK87,
                ),
                ft.Text(
                    "Estos son algunos de los últimos trabajos realizados por las ONG de Ushuaia, dedicados a ayudar a la comunidad y mejorar la calidad de vida.",
                    size=16,
                    text_align=ft.TextAlign.CENTER,
                    color=ft.colors.BLACK54,
                )
            ],
        ),
        padding=30,
        border_radius=ft.border_radius.all(15),
    )

    page.add(titulo, carrusel)

    # Actualizar la página
    page.update()


# Ejecutar la aplicación
ft.app(target=main)