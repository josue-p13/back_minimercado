# 🚀 INICIO RÁPIDO - Sistema de Minimercado

## 📦 1. INSTALAR DEPENDENCIAS

```bash
pip install -r requirements.txt
```

## ▶️ 2. EJECUTAR LA APLICACIÓN

```bash
python api_main.py
```

O alternativamente:

```bash
uvicorn api_main:app --reload --host 0.0.0.0 --port 8000
```

## 🌐 3. ABRIR EN EL NAVEGADOR

- **Login**: http://localhost:8000/login
- **Documentación API**: http://localhost:8000/docs

---

## 👥 USUARIOS DE PRUEBA

### 🔴 ADMINISTRADOR
```
Usuario:    admin
Contraseña: admin123
```
**Funcionalidades:**
- ✅ Gestión de usuarios, productos, proveedores, clientes
- ✅ **REPORTES** (ventas, inventario, cierres de caja, compras)
- ✅ Acceso completo al sistema

**Dashboard:** http://localhost:8000/admin

---

### 🟢 CAJERO
```
Usuario:    cajero
Contraseña: cajero123
```
**Funcionalidades:**
- ✅ Apertura/Cierre de caja
- ✅ Punto de Venta (POS)
- ✅ Registro de ventas

**Dashboard:** http://localhost:8000/caja

---

### 🟡 AUXILIAR
```
Usuario:    auxiliar
Contraseña: auxiliar123
```
**Funcionalidades:**
- ✅ **REGISTRO DE COMPRAS** a proveedores
- ✅ Historial de compras
- ✅ Consulta de inventario

**Dashboard:** http://localhost:8000/auxiliar

---

## ✨ LO QUE SE AGREGÓ

### ✅ Módulo de COMPRAS (Auxiliar)
- Registrar compras a proveedores
- Actualización automática de stock
- Historial con filtros

### ✅ Módulo de REPORTES (Admin)
- Reporte de ventas por fecha
- Productos más vendidos
- Inventario valorizado
- Cierres de caja con cuadre
- Reporte de compras

---

**¡LISTO! El servidor creará automáticamente:**
- ✅ Base de datos SQLite
- ✅ Tablas necesarias
- ✅ 3 usuarios de prueba

**Presiona Ctrl+C para detener el servidor**