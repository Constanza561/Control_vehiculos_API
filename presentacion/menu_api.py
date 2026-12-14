from auxiliares.menus import MENU_CRUD, MENU_PRINCIPAL
from presentacion.presentacion_albums import (
    ui_actualizar_album,
    ui_crear_album,
    ui_eliminar_album,
    ui_listar_albums,
    ui_obtener_album_por_id,
)
from presentacion.presentacion_comments import (
    ui_actualizar_comment,
    ui_crear_comment,
    ui_eliminar_comment,
    ui_listar_comments,
    ui_obtener_comment_por_id,
)
from presentacion.presentacion_photos import (
    ui_actualizar_photo,
    ui_crear_photo,
    ui_eliminar_photo,
    ui_listar_photos,
    ui_obtener_photo_por_id,
)
from presentacion.presentacion_posts import (
    ui_actualizar_post,
    ui_crear_post,
    ui_eliminar_post,
    ui_listar_posts,
    ui_obtener_post_por_id,
)
from presentacion.presentacion_todos import (
    ui_actualizar_todo,
    ui_crear_todo,
    ui_eliminar_todo,
    ui_listar_todos,
    ui_obtener_todo_por_id,
)
from presentacion.presentacion_users import (
    ui_actualizar_user,
    ui_crear_user,
    ui_eliminar_user,
    ui_listar_users,
    ui_obtener_user_por_id,
)


def _mostrar_menu_crud(nombre_recurso: str) -> str:
    print(f"\n--- Submenú: {nombre_recurso} ---")
    for clave, texto in MENU_CRUD.items():
        print(f"{clave}. {texto}")
    return input("Selecciona una opción: ").strip()


def _ejecutar_submenu(
    nombre_recurso: str,
    fn_listar,
    fn_por_id,
    fn_crear,
    fn_actualizar,
    fn_eliminar,
) -> None:
    while True:
        opcion = _mostrar_menu_crud(nombre_recurso)
        if opcion == "1":
            fn_listar()
        elif opcion == "2":
            fn_por_id()
        elif opcion == "3":
            fn_crear()
        elif opcion == "4":
            fn_actualizar()
        elif opcion == "5":
            fn_eliminar()
        elif opcion == "6":
            break
        else:
            print(f"Opción no válida en el submenú de {nombre_recurso}.")


def ejecutar_submenu_posts() -> None:
    _ejecutar_submenu(
        "posts",
        ui_listar_posts,
        ui_obtener_post_por_id,
        ui_crear_post,
        ui_actualizar_post,
        ui_eliminar_post,
    )


def ejecutar_submenu_comments() -> None:
    _ejecutar_submenu(
        "comments",
        ui_listar_comments,
        ui_obtener_comment_por_id,
        ui_crear_comment,
        ui_actualizar_comment,
        ui_eliminar_comment,
    )


def ejecutar_submenu_albums() -> None:
    _ejecutar_submenu(
        "albums",
        ui_listar_albums,
        ui_obtener_album_por_id,
        ui_crear_album,
        ui_actualizar_album,
        ui_eliminar_album,
    )


def ejecutar_submenu_photos() -> None:
    _ejecutar_submenu(
        "photos",
        ui_listar_photos,
        ui_obtener_photo_por_id,
        ui_crear_photo,
        ui_actualizar_photo,
        ui_eliminar_photo,
    )


def ejecutar_submenu_todos() -> None:
    _ejecutar_submenu(
        "todos",
        ui_listar_todos,
        ui_obtener_todo_por_id,
        ui_crear_todo,
        ui_actualizar_todo,
        ui_eliminar_todo,
    )


def ejecutar_submenu_users() -> None:
    _ejecutar_submenu(
        "users",
        ui_listar_users,
        ui_obtener_user_por_id,
        ui_crear_user,
        ui_actualizar_user,
        ui_eliminar_user,
    )


def ejecutar_menu_api() -> None:
    submenus = {
        "1": ejecutar_submenu_posts,
        "2": ejecutar_submenu_comments,
        "3": ejecutar_submenu_albums,
        "4": ejecutar_submenu_photos,
        "5": ejecutar_submenu_todos,
        "6": ejecutar_submenu_users,
    }
    while True:
        print("\n=== API JSONPlaceholder - Menú Principal ===")
        for clave, grupo in MENU_PRINCIPAL.items():
            print(f"{clave}. {grupo}")
        opcion = input("Selecciona un grupo: ").strip()

        if opcion == "0":
            print("Saliendo del menú de la API JSONPlaceholder...")
            break
        submenu = submenus.get(opcion)
        if submenu:
            submenu()
        else:
            print("Opción no válida. Intenta nuevamente.")
