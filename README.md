# 🛒 Sistema de Gestión de Minimercado

Sistema completo de gestión para minimercados con FastAPI (Backend) + HTML/JS (Frontend integrado).

## 📋 Descripción

Aplicación web para gestionar:
- **Inventario de productos** (con códigos de barras)
- **Ventas** (Punto de Venta - POS)
- **Compras a proveedores**
- **Caja** (Apertura/Cierre)
- **Clientes y Proveedores**
- **Usuarios** (Multi-rol: Admin, Cajero, Auxiliar)
- **Reportes** administrativos

---

## 🚀 Instalación y Ejecución

### 1. **Requisitos**
- Python 3.8+
- pip (gestor de paquetes de Python)

### 2. **Instalar dependencias**

```bash
pip install -r requirements.txt
```

### 3. **Ejecutar la aplicación**

```bash
# Opción 1: Con uvicorn directamente
uvicorn api_main:app --reload --host 0.0.0.0 --port 8000

# Opción 2: Ejecutar el archivo principal
python api_main.py
```

### 4. **Acceder a la aplicación**

Abre tu navegador en:
- **Aplicación Web**: http://localhost:8000
- **Login**: http://localhost:8000/login
- **Documentación API (Swagger)**: http://localhost:8000/docs
- **ReDoc (Documentación alternativa)**: http://localhost:8000/redoc

---

## 👥 USUARIOS DE PRUEBA

El sistema crea automáticamente 3 usuarios al iniciar:

### 🔴 **ADMINISTRADOR**
```
Usuario:  admin
Contraseña: admin123
```
**Permisos:**
- Gestión completa de usuarios
- Gestión de productos, proveedores, clientes
- Visualización de ventas
- **Reportes** (ventas, inventario, cierres, compras)
- Acceso a todos los módulos

### 🟢 **CAJERO**
```
Usuario:  cajero
Contraseña: cajero123
```
**Permisos:**
- Apertura y cierre de caja
- Punto de Venta (POS)
- Registro de ventas
- Consulta de productos

### 🟡 **AUXILIAR**
```
Usuario:  auxiliar
Contraseña: auxiliar123
```
**Permisos:**
- **Registro de compras a proveedores**
- Gestión de inventario (reabastecimiento)
- Consulta de productos
- Historial de compras

---

## 📁 Estructura del Proyecto

```
back_minimercado/
├── api_main.py              # Archivo principal (FastAPI)
├── requirements.txt         # Dependencias Python
├── app/
│   ├── controllers/         # Controladores (lógica HTTP)
│   ├── services/           # Lógica de negocio
│   ├── repositories/       # Acceso a base de datos
│   ├── models/             # Modelos de datos
│   └── database/
│       ├── connection.py   # Conexión SQLite
│       └── minimercado.db  # Base de datos (se crea automáticamente)
├── templates/              # Vistas HTML (Jinja2)
│   ├── login/
│   ├── roles/             # Dashboards por rol
│   ├── productos/
│   ├── ventas/
│   ├── compras/           # NUEVO - Módulo de compras
│   ├── reportes/          # NUEVO - Módulo de reportes
│   └── ...
└── static/                 # Archivos CSS y JavaScript
    ├── css/
    └── js/
```

---

## 🔧 Tecnologías Utilizadas

### Backend
- **FastAPI** - Framework web moderno y rápido
- **SQLite** - Base de datos embebida
- **Pydantic** - Validación de datos
- **python-jose** - JWT para autenticación
- **passlib** - Hash de contraseñas (bcrypt)

### Frontend
- **HTML5 + CSS3**
- **JavaScript (Vanilla)** - Sin frameworks
- **Jinja2** - Motor de templates

---

## 📊 Funcionalidades por Rol

### 👨‍💼 ADMINISTRADOR
1. **Dashboard**: Resumen general de productos, ventas, usuarios
2. **Gestión de Usuarios**: CRUD completo
3. **Gestión de Productos**: CRUD con código de barras
4. **Gestión de Proveedores**: CRUD
5. **Gestión de Clientes**: CRUD
6. **Historial de Ventas**: Visualización completa
7. **📊 REPORTES** (NUEVO):
   - Reporte de ventas por fecha
   - Productos más vendidos
   - Inventario valorizado
   - Cierres de caja (con cuadre)
   - Reporte de compras

### 👨‍💻 CAJERO
1. **Dashboard Caja**: Estado de caja actual
2. **Apertura de Caja**: Registrar monto inicial
3. **Punto de Venta (POS)**:
   - Búsqueda de productos por nombre o código de barras
   - Carrito de compra
   - Métodos de pago (Efectivo, Tarjeta, Transferencia)
   - Cálculo de cambio
4. **Cierre de Caja**: Cuadre de efectivo

### 📦 AUXILIAR (NUEVO - COMPLETO)
1. **Dashboard**: Alertas de stock, proveedores, compras recientes
2. **📦 REGISTRO DE COMPRAS** (NUEVO):
   - Selección de proveedor
   - Búsqueda de productos
   - Ingreso de cantidades y precios de compra
   - Registro de compra (actualiza stock automáticamente)
3. **Historial de Compras**:
   - Visualización de todas las compras
   - Filtros por fecha y proveedor
   - Detalle de cada compra

---

## 🗄️ Base de Datos

### Tablas del Sistema

#### Tablas Principales
- `usuario` - Usuarios del sistema (Admin, Cajero, Auxiliar)
- `producto` - Inventario de productos
- `proveedor` - Proveedores
- `cliente` - Clientes
- `caja` - Registro de aperturas/cierres de caja
- `venta` - Ventas realizadas
- `detalle_venta` - Detalle de productos por venta

#### ✅ Tablas Nuevas (Módulo de Compras)
- `compra` - Registro de compras a proveedores
- `detalle_compra` - Detalle de productos por compra

---

## 🔌 API REST - Endpoints Principales

### Autenticación
- `POST /api/auth/login` - Iniciar sesión
- `POST /api/auth/register` - Registrar usuario
- `POST /api/auth/validate` - Validar token

### Productos (Inventario)
- `GET /api/inventario/productos` - Listar productos
- `POST /api/inventario/productos` - Crear producto
- `PUT /api/inventario/productos/{id}` - Actualizar producto
- `DELETE /api/inventario/productos/{id}` - Eliminar producto
- `GET /api/inventario/alertas` - Productos con stock bajo

### Proveedores
- `GET /api/proveedores` - Listar proveedores
- `POST /api/proveedores` - Crear proveedor
- `PUT /api/proveedores/{id}` - Actualizar proveedor
- `DELETE /api/proveedores/{id}` - Eliminar proveedor

### Ventas
- `POST /api/ventas` - Registrar venta
- `GET /api/ventas` - Listar ventas
- `GET /api/ventas/{id}` - Detalle de venta

### Caja
- `POST /api/caja/abrir` - Abrir caja
- `POST /api/caja/cerrar` - Cerrar caja
- `GET /api/caja/actual` - Obtener caja actual
- `GET /api/caja` - Historial de cajas

### ✅ Compras (NUEVO)
- `POST /api/compras` - Registrar compra
- `GET /api/compras` - Listar compras
- `GET /api/compras/{id}` - Detalle de compra
- `GET /api/compras/proveedor/{id}` - Compras por proveedor

### ✅ Reportes (NUEVO)
- `GET /api/reportes/ventas?fecha_inicio=...&fecha_fin=...` - Reporte de ventas
- `GET /api/reportes/productos-mas-vendidos?limite=10` - Top productos
- `GET /api/reportes/inventario-valorizado` - Inventario valorizado
- `GET /api/reportes/cierres-caja` - Cierres de caja
- `GET /api/reportes/compras?fecha_inicio=...&fecha_fin=...` - Reporte de compras

---

## 🧪 Pruebas

El proyecto incluye pruebas automatizadas:

```bash
# Ejecutar todas las pruebas
pytest

# Ejecutar con cobertura
pytest --cov=app --cov-report=html
```

---

## 📝 Notas Importantes

1. **Base de Datos**: Se crea automáticamente en `app/database/minimercado.db` al iniciar la aplicación.

2. **Usuarios de Prueba**: Se crean automáticamente al ejecutar el servidor por primera vez.

3. **Stock Automático**: Las compras actualizan el stock de productos automáticamente.

4. **Validaciones**:
   - No se puede vender sin caja abierta
   - No se puede vender más stock del disponible
   - Los cierres de caja calculan cuadre automáticamente

5. **Seguridad**:
   - Contraseñas hasheadas con bcrypt
   - Autenticación con JWT (en desarrollo)
   - Validación de datos con Pydantic

---

## 🆕 ¿Qué se agregó en esta versión?

### ✅ Módulo de COMPRAS (Auxiliar)
- Registro completo de compras a proveedores
- Actualización automática de stock
- Historial de compras con filtros
- Vista detallada de cada compra

### ✅ Módulo de REPORTES (Admin)
- Reporte de ventas con análisis por método de pago
- Top de productos más vendidos
- Inventario valorizado con alertas
- Cierres de caja con cuadre automático
- Reporte de compras por proveedor

### ✅ Panel Auxiliar
- Dashboard completo con resumen
- Alertas de stock bajo
- Acceso rápido a funcionalidades

---

## 🐛 Solución de Problemas

### Error: "Port already in use"
```bash
# Cambiar el puerto
uvicorn api_main:app --reload --port 8001
```

### Error: "Module not found"
```bash
# Reinstalar dependencias
pip install -r requirements.txt
```

### Error: "Database is locked"
```bash
# Cerrar todas las conexiones y reiniciar
rm app/database/minimercado.db
python api_main.py
```

---

## 📧 Contacto y Soporte

Para dudas o problemas, consulta la documentación de la API en:
- http://localhost:8000/docs (Swagger UI)

---

## 📜 Licencia

Este proyecto es de uso educativo y demostrativo.

---

**¡Listo para usar! 🚀**

Inicia el servidor y accede con cualquiera de los 3 usuarios de prueba mencionados arriba.