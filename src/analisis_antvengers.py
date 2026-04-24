import requests
import pandas as pd
import numpy as np

print("Cargando datos desde Spring Boot...")

# =========================
# CONSUMO DE API SPRING BOOT
# =========================

url_usuarios = "http://localhost:8080/antvengersapi/v1/usuarios"
url_gastos = "http://localhost:8080/antvengersapi/v1/gastos"
url_categorias = "http://localhost:8080/antvengersapi/v1/categorias"

try:
    response_usuarios = requests.get(url_usuarios)
    response_gastos = requests.get(url_gastos)
    response_categorias = requests.get(url_categorias)

    # Convertir JSON a listas
    data_usuarios = response_usuarios.json()
    data_gastos = response_gastos.json()
    data_categorias = response_categorias.json()

    print("\nDatos recibidos correctamente\n")

except Exception as e:
    print("Error consumiendo la API:", e)

# =========================
# DATAFRAMES
# =========================

df_usuarios = pd.DataFrame(data_usuarios)
df_gastos = pd.DataFrame(data_gastos)
df_categorias = pd.DataFrame(data_categorias)

print("=== USUARIOS ===")
print(df_usuarios)

print("\n=== GASTOS ===")
print(df_gastos)

print("\n=== CATEGORIAS ===")
print(df_categorias)

# =========================
# ANALISIS SIMPLE CON PANDAS
# =========================

# Si existen datos en gastos
if not df_gastos.empty:

    print("\n=== ANALISIS DE GASTOS ===")

    # Total de gastos registrados
    total_gastos = len(df_gastos)
    print(f"Total de gastos registrados: {total_gastos}")

    # Validar si existe columna valor
    if "valor" in df_gastos.columns:

        promedio_gasto = df_gastos["valor"].mean()
        suma_total = df_gastos["valor"].sum()
        gasto_maximo = df_gastos["valor"].max()

        print(f"Promedio de gastos: {promedio_gasto}")
        print(f"Suma total de gastos: {suma_total}")
        print(f"Gasto más alto: {gasto_maximo}")

        # Top 3 gastos más altos
        top3 = df_gastos.nlargest(3, "valor")
        print("\nTop 3 gastos más altos:")
        print(top3)

    else:
        print("La columna 'valor' no existe en gastos")

else:
    print("\nNo hay datos en la tabla gastos")

# =========================
# ANALISIS SIMPLE DE USUARIOS
# =========================

if not df_usuarios.empty:

    print("\n=== ANALISIS DE USUARIOS ===")

    total_usuarios = len(df_usuarios)
    print(f"Total de usuarios registrados: {total_usuarios}")

    # Si existe edad
    if "edad" in df_usuarios.columns:
        edad_promedio = df_usuarios["edad"].mean()
        print(f"Edad promedio de usuarios: {edad_promedio}")

else:
    print("\nNo hay usuarios registrados")

print("\nProceso finalizado correctamente")