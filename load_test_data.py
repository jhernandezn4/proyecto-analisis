"""
Script para cargar datos de prueba en el sistema de inventario.

Ejecutar después de levantar la aplicación:
    python load_test_data.py
"""

import requests
import json

BASE_URL = "http://localhost:8000/productos/"

productos_prueba = [
    {
        "nombre": "Laptop Dell XPS 15",
        "codigo": "LAP-001",
        "descripcion": "Laptop de alto rendimiento con procesador Intel i7 de 11va generación, 16GB RAM, SSD 512GB",
        "precio": 1299.99,
        "cantidad_stock": 15,
        "activo": True
    },
    {
        "nombre": "Mouse Logitech MX Master 3",
        "codigo": "MOU-001",
        "descripcion": "Mouse ergonómico inalámbrico con sensor de alta precisión y múltiples botones programables",
        "precio": 99.99,
        "cantidad_stock": 50,
        "activo": True
    },
    {
        "nombre": "Teclado Mecánico Keychron K2",
        "codigo": "TEC-001",
        "descripcion": "Teclado mecánico RGB inalámbrico con switches Brown, diseño compacto 75%",
        "precio": 89.99,
        "cantidad_stock": 30,
        "activo": True
    },
    {
        "nombre": "Monitor LG UltraWide 34",
        "codigo": "MON-001",
        "descripcion": "Monitor curvo ultrawide 34 pulgadas, resolución 3440x1440, 144Hz",
        "precio": 599.99,
        "cantidad_stock": 10,
        "activo": True
    },
    {
        "nombre": "Webcam Logitech C920",
        "codigo": "WEB-001",
        "descripcion": "Webcam HD 1080p con micrófono estéreo integrado y corrección de luz automática",
        "precio": 79.99,
        "cantidad_stock": 25,
        "activo": True
    },
    {
        "nombre": "Auriculares Sony WH-1000XM4",
        "codigo": "AUR-001",
        "descripcion": "Auriculares inalámbricos con cancelación de ruido adaptativa y audio de alta resolución",
        "precio": 349.99,
        "cantidad_stock": 20,
        "activo": True
    },
    {
        "nombre": "Tablet iPad Pro 12.9",
        "codigo": "TAB-001",
        "descripcion": "Tablet iPad Pro con chip M2, pantalla Liquid Retina XDR de 12.9 pulgadas, 256GB",
        "precio": 1099.99,
        "cantidad_stock": 8,
        "activo": True
    },
    {
        "nombre": "Disco Duro Externo WD 2TB",
        "codigo": "HDD-001",
        "descripcion": "Disco duro externo portátil USB 3.0, 2TB de capacidad, compatible con PC y Mac",
        "precio": 79.99,
        "cantidad_stock": 40,
        "activo": True
    },
    {
        "nombre": "SSD Samsung 970 EVO 1TB",
        "codigo": "SSD-001",
        "descripcion": "SSD NVMe M.2 1TB, velocidades de lectura hasta 3,500 MB/s",
        "precio": 129.99,
        "cantidad_stock": 35,
        "activo": True
    },
    {
        "nombre": "Router TP-Link AX3000",
        "codigo": "ROU-001",
        "descripcion": "Router WiFi 6 de doble banda, velocidades hasta 3 Gbps, 4 antenas",
        "precio": 149.99,
        "cantidad_stock": 18,
        "activo": True
    },
    {
        "nombre": "Impresora HP LaserJet Pro",
        "codigo": "IMP-001",
        "descripcion": "Impresora láser monocromática con WiFi, velocidad 40 ppm",
        "precio": 299.99,
        "cantidad_stock": 12,
        "activo": True
    },
    {
        "nombre": "Hub USB-C 7 en 1",
        "codigo": "HUB-001",
        "descripcion": "Adaptador multipuerto USB-C con HDMI 4K, USB 3.0, lector SD/TF y carga PD",
        "precio": 39.99,
        "cantidad_stock": 60,
        "activo": True
    },
    {
        "nombre": "Cable HDMI 2.1 Premium",
        "codigo": "CAB-001",
        "descripcion": "Cable HDMI 2.1 de 2 metros, soporta 8K@60Hz y 4K@120Hz",
        "precio": 24.99,
        "cantidad_stock": 100,
        "activo": True
    },
    {
        "nombre": "Soporte para Laptop Ajustable",
        "codigo": "SOP-001",
        "descripcion": "Soporte ergonómico para laptop con 6 niveles de ajuste, aluminio",
        "precio": 34.99,
        "cantidad_stock": 45,
        "activo": True
    },
    {
        "nombre": "Cámara Web Razer Kiyo",
        "codigo": "WEB-002",
        "descripcion": "Webcam para streaming con anillo de luz LED integrado, 1080p 60fps",
        "precio": 99.99,
        "cantidad_stock": 15,
        "activo": False
    }
]


def cargar_datos():
    """Carga los datos de prueba en la base de datos."""
    print("=" * 60)
    print("🚀 CARGANDO DATOS DE PRUEBA - Sistema de Gestión de Inventario")
    print("=" * 60)
    print()
    
    exitosos = 0
    fallidos = 0
    
    for i, producto in enumerate(productos_prueba, 1):
        try:
            print(f"[{i}/{len(productos_prueba)}] Creando: {producto['nombre']}...", end=" ")
            
            response = requests.post(BASE_URL, json=producto)
            
            if response.status_code == 201:
                print("✅ Éxito")
                exitosos += 1
            else:
                print(f"❌ Error {response.status_code}")
                print(f"    Detalle: {response.json()}")
                fallidos += 1
                
        except Exception as e:
            print(f"❌ Excepción: {str(e)}")
            fallidos += 1
    
    print()
    print("=" * 60)
    print("📊 RESUMEN")
    print("=" * 60)
    print(f"✅ Productos creados exitosamente: {exitosos}")
    print(f"❌ Productos fallidos: {fallidos}")
    print(f"📦 Total procesado: {len(productos_prueba)}")
    print()
    
    # Obtener estadísticas
    try:
        stats_response = requests.get("http://localhost:8000/productos/stats/resumen")
        if stats_response.status_code == 200:
            stats = stats_response.json()
            print("=" * 60)
            print("📈 ESTADÍSTICAS DEL INVENTARIO")
            print("=" * 60)
            print(f"Total de productos: {stats['total_productos']}")
            print(f"Productos activos: {stats['productos_activos']}")
            print(f"Productos inactivos: {stats['productos_inactivos']}")
            print(f"Valor total del inventario: ${stats['valor_total_inventario']:,.2f}")
    except Exception as e:
        print(f"No se pudieron obtener estadísticas: {str(e)}")
    
    print()
    print("=" * 60)
    print("🌐 Accede a la documentación en:")
    print("   📚 Swagger UI: http://localhost:8000/docs")
    print("   📖 ReDoc: http://localhost:8000/redoc")
    print("=" * 60)


if __name__ == "__main__":
    try:
        # Verificar que la API esté disponible
        print("🔍 Verificando conexión con la API...")
        response = requests.get("http://localhost:8000/health")
        if response.status_code == 200:
            print("✅ Conexión establecida con la API")
            print()
            cargar_datos()
        else:
            print("❌ La API no está disponible. Asegúrate de que el servidor esté ejecutándose.")
    except requests.exceptions.ConnectionError:
        print("❌ No se pudo conectar con la API.")
        print("   Asegúrate de que el servidor esté ejecutándose en http://localhost:8000")
        print("   Ejecuta: docker-compose up --build")
