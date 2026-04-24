from src.api_client import listar_categorias, crear_categoria

print("Creando categoría...")
categoria = crear_categoria("Tecnología", "Artículos tecnológicos")
print("Categoría creada:", categoria)

print("\nListando categorías...")
categorias = listar_categorias()
print("Categorías:", categorias)
