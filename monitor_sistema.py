#!/usr/bin/env python3
import psutil
from datetime import datetime

#Medimos y guardamos en variables 
cpu = psutil.cpu_percent(interval=1)
memoria = psutil.virtual_memory().percent
disco = psutil.disk_usage('/').percent
fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

#Ahora armamos el reporte para llamar a esos valores
reporte = f"""
--- REPORTE DEL SISTEMA ---
Fecha: {fecha}
Uso de CPU: {cpu}%
Uso de RAM: {memoria}%
Uso de Disco: {disco}%
---------------------------
"""

#Lo mandamos al archivo
with open("reporte_bunker.log", "a") as archivo:
    archivo.write(reporte)

#Listo :D