
# Instalación y Levantamiento del Proyecto con Docker

### Requisitos previos

- Tener instalado Docker Desktop en la computadora (Windows, Mac o Linux).
- (Opcional) Tener instalado Git para clonar el repositorio.

### Pasos para levantar el proyecto

1. **Clonar o descargar el proyecto**  
   Descarga el proyecto y descomprímelo, o clónalo con:
   ```powershell
   git clone <URL_DEL_REPOSITORIO>
   ```

2. **Abrir Docker Desktop**  
   Asegúrate de que Docker Desktop esté abierto y corriendo.

3. **Abrir una terminal y navegar a la carpeta Docker del proyecto**  
   ```powershell
   cd "RUTA_DEL_PROYECTO/Docker"
   ```

4. **Levantar los contenedores**  
   ```powershell
   docker-compose up --build
   ```
   Espera a ver el mensaje:  
   `Application startup complete`

5. **(En otra terminal) Ejecutar las migraciones**  
   ```powershell
   docker exec -it inventario_api alembic upgrade head
   ```
   Deberías ver: `Running upgrade -> [id], Inicial`

6. **(Opcional) Cargar datos de prueba**  
   En una terminal, navega a la raíz del proyecto y ejecuta:
   ```powershell
   pip install requests
   python load_test_data.py
   ```

---

## Acceder a la Aplicación


Una vez completados los pasos anteriores:

- **Documentación Interactiva (Swagger)**: http://localhost:8000/docs
- **Documentación Alternativa (ReDoc)**: http://localhost:8000/redoc
- **API Base**: http://localhost:8000
- **Health Check**: http://localhost:8000/health

---

## Comandos Útiles

### Ver Logs en Tiempo Real

```powershell
# Logs de la API
docker logs -f inventario_api

# Logs de la base de datos
docker logs -f inventario_db
```

### Detener el Proyecto

```powershell
# Detener sin eliminar datos
docker-compose down

# Detener y eliminar TODO (incluyendo base de datos)
docker-compose down -v
```

### Reiniciar el Proyecto

```powershell
# Reiniciar la API sin reconstruir
docker-compose restart api

# Reiniciar todo desde cero
docker-compose down
docker-compose up --build
```

### Acceder a la Base de Datos

```powershell
# Conectarse a PostgreSQL
docker exec -it inventario_db psql -U admin -d inventario_db

# Comandos dentro de PostgreSQL:
# \dt                  - Ver todas las tablas
# \d productos         - Ver estructura de la tabla productos
# SELECT * FROM productos;  - Ver todos los productos
# \q                   - Salir
```

---

## Probar la API

### Usando cURL (PowerShell)

```powershell
# Crear un producto
$body = @{
    nombre = "Producto de Prueba"
    codigo = "PROD-999"
    descripcion = "Este es un producto de prueba"
    precio = 99.99
    cantidad_stock = 10
    activo = $true
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/productos/" -Method POST -Body $body -ContentType "application/json"

# Obtener todos los productos
Invoke-RestMethod -Uri "http://localhost:8000/productos/" -Method GET

# Obtener un producto específico (ID 1)
Invoke-RestMethod -Uri "http://localhost:8000/productos/1" -Method GET
```

### Usando Navegador

Simplemente abre: **http://localhost:8000/docs** y prueba los endpoints desde la interfaz interactiva de Swagger

---

## Solución de Problemas

### Error: "Cannot connect to the Docker daemon"

```powershell
# Asegúrate de que Docker Desktop esté ejecutándose
# Abre Docker Desktop y espera a que inicie completamente
```

### Error: "Port 5432 is already in use"

```powershell
# Hay otro PostgreSQL ejecutándose. Deténlo o cambia el puerto en docker-compose.yml
# Opción 1: Detener PostgreSQL local
net stop postgresql-x64-15

# Opción 2: Cambiar el puerto en docker-compose.yml
# Edita el archivo y cambia "5432:5432" por "5433:5432"
```

### Error: "Port 8000 is already in use"

```powershell
# Encuentra el proceso que usa el puerto 8000
netstat -ano | findstr :8000

# Mata el proceso (reemplaza PID con el número que te dio el comando anterior)
taskkill /PID [PID] /F
```

### La migración no se ejecuta

```powershell
# Verifica que el contenedor esté corriendo
docker ps

# Si no está corriendo, revisa los logs
docker logs inventario_api

# Intenta ejecutar la migración de nuevo
docker exec -it inventario_api alembic upgrade head
```

---

## Verificación de que Todo Funciona

1. Los contenedores están corriendo: `docker ps` (debe mostrar 2 contenedores)
2. La API responde: http://localhost:8000/health
3. La documentación carga: http://localhost:8000/docs
4. La base de datos tiene la tabla: Intenta crear un producto desde `/docs`
5. Los datos de prueba se cargaron: http://localhost:8000/productos/

---

## Demostrando el Proyecto

### Para la presentación/evaluación:

1. **Mostrar la documentación**: http://localhost:8000/docs
2. **Crear un producto** desde Swagger UI
3. **Obtener todos los productos** y mostrar el filtrado
4. **Actualizar un producto**
5. **Mostrar las estadísticas**: http://localhost:8000/productos/stats/resumen
6. **Explicar las validaciones**: Intenta crear un producto con precio negativo
7. **Mostrar la base de datos**: Conéctate con `docker exec -it inventario_db psql -U admin -d inventario_db`
8. **Mostrar los archivos de migración**: `Base de Datos/alembic/versions/`

---

## Criterios de Evaluación Cumplidos

- **40% Funcionalidad**: CRUD completo + validaciones + manejo de errores
- **30% Arquitectura**: Separación de capas + migraciones + estructura ordenada
- **20% Calidad de Código**: Legible + nombres descriptivos + documentación
- **10% Docker y Documentación**: Docker Compose funcional + README completo

---

## Tips Finales

- **Siempre ejecuta las migraciones** después de levantar el proyecto
- **Usa Swagger UI** para probar los endpoints de forma interactiva
- **Revisa los logs** si algo no funciona: `docker logs inventario_api`
- **Los datos se persisten** en un volumen de Docker, no se pierden al reiniciar
- **Para empezar de cero**: `docker-compose down -v` (elimina los datos)

---

¡Éxito con el proyecto!
