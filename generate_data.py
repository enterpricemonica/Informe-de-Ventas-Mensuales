import csv
import random
from datetime import datetime, timedelta

# Lista de productos
products = ['Producto A', 'Producto B', 'Producto C', 'Producto D', 'Producto E']

# Fecha de inicio
start_date = datetime(2023, 1, 1)

# Número de días
num_days = 365

# Número de registros
num_records = 1000

with open('ventas_sinteticas.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['fecha', 'producto', 'cantidad', 'precio'])
    
    for _ in range(num_records):
        # Fecha aleatoria
        random_days = random.randint(0, num_days - 1)
        fecha = start_date + timedelta(days=random_days)
        fecha_str = fecha.strftime('%Y-%m-%d')
        
        # Producto aleatorio
        producto = random.choice(products)
        
        # Cantidad aleatoria
        cantidad = random.randint(1, 100)
        
        # Precio aleatorio
        precio = round(random.uniform(10.0, 500.0), 2)
        
        writer.writerow([fecha_str, producto, cantidad, precio])

print("Datos sintéticos generados en ventas_sinteticas.csv")

#esta pagina tiene la funcion de generar datos sintéticos de ventas y guardarlos en un archivo CSV llamado 'ventas_sinteticas.csv'.