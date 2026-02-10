# 📊 REPORTES ADMINISTRATIVOS - DOCUMENTACIÓN

## ✅ Estado General
Todos los reportes del sistema están **funcionando correctamente** y han sido probados exitosamente.

---

## 📋 Reportes Disponibles

### 1. 💰 Reporte de Ventas
**Endpoint:** `GET /api/reportes/ventas`

**Parámetros:**
- `fecha_inicio` (requerido): Fecha de inicio en formato YYYY-MM-DD
- `fecha_fin` (requerido): Fecha de fin en formato YYYY-MM-DD

**Respuesta incluye:**
- **Resumen general:**
  - Total de ventas
  - Total vendido ($)
  - Promedio por venta
  - Venta mínima
  - Venta máxima
- **Detalle de ventas:**
  - ID de venta
  - Fecha y hora
  - Total
  - Método de pago
  - Cliente
  - Vendedor
- **Análisis por método de pago:**
  - Cantidad de ventas por método
  - Total por método de pago

**Vista Web:** `/admin/reportes` → Reporte de Ventas

---

### 2. 📦 Productos Más Vendidos
**Endpoint:** `GET /api/reportes/productos-mas-vendidos`

**Parámetros:**
- `limite` (opcional, default=10): Cantidad de productos a mostrar

**Respuesta incluye:**
- ID del producto
- Nombre
- Precio actual
- Stock actual
- Total vendido (unidades)
- Ingresos generados ($)
- Número de ventas

**Vista Web:** `/admin/reportes` → Productos Más Vendidos

---

### 3. 📋 Inventario Valorizado
**Endpoint:** `GET /api/reportes/inventario-valorizado`

**Parámetros:** Ninguno

**Respuesta incluye:**
- **Resumen del inventario:**
  - Total de productos
  - Total de unidades
  - Valor total del inventario ($)
  - Productos con stock bajo
- **Detalle por producto:**
  - ID y nombre
  - Precio y stock
  - Stock mínimo
  - Valor del stock ($)
  - Proveedor
  - Estado del stock (Bajo/Medio/Suficiente)

**Vista Web:** `/admin/reportes` → Inventario Valorizado

---

### 4. 💵 Cierres de Caja
**Endpoint:** `GET /api/reportes/cierres-caja`

**Parámetros:**
- `fecha_inicio` (opcional): Filtrar desde esta fecha
- `fecha_fin` (opcional): Filtrar hasta esta fecha

**Respuesta incluye:**
- ID de caja
- Fecha de apertura y cierre
- Monto inicial y final
- Estado (Abierta/Cerrada)
- Usuario responsable
- **Para cajas cerradas:**
  - Número de ventas
  - Total de ventas ($)
  - Monto esperado ($)
  - Diferencia en el cuadre ($)
  - Indicador de cuadre correcto (✅/❌)

**Vista Web:** `/admin/reportes` → Cierres de Caja

---

### 5. 🚚 Reporte de Compras
**Endpoint:** `GET /api/reportes/compras`

**Parámetros:**
- `fecha_inicio` (requerido): Fecha de inicio en formato YYYY-MM-DD
- `fecha_fin` (requerido): Fecha de fin en formato YYYY-MM-DD

**Respuesta incluye:**
- **Resumen general:**
  - Total de compras
  - Total gastado ($)
  - Promedio por compra
- **Detalle de compras:**
  - ID de compra
  - Fecha
  - Total
  - Proveedor
  - Usuario que registró
  - Observaciones
- **Análisis por proveedor:**
  - Cantidad de compras por proveedor
  - Total gastado por proveedor

**Vista Web:** `/admin/reportes` → Reporte de Compras

---

## 🎯 Pruebas Realizadas

✅ **Todos los reportes han sido probados y funcionan correctamente:**

```bash
# Ejecutar pruebas
source .venv/bin/activate
python3 test_reportes.py
```

**Resultado:** ✅ Todas las pruebas pasaron exitosamente

---

## 🔧 Archivos Relacionados

### Backend
- **Controlador:** `app/controllers/reporte_controller.py`
- **Servicio:** `app/services/reporte_service.py`
- **Endpoints:** `api_main.py` (líneas 522-566)

### Frontend
- **HTML:** `templates/reportes/reportes.html`
- **JavaScript:** `static/js/reportes/reportes.js`
- **CSS:** Integrado en `static/css/roles/admin.css`

### Pruebas
- **Script de prueba:** `test_reportes.py`

---

## 🚀 Uso Desde el Frontend

### Acceso Web
1. Iniciar sesión como **Admin**
2. Ir a `/admin/reportes` o hacer clic en "Reportes" en el dashboard
3. Seleccionar el tipo de reporte deseado
4. Configurar filtros (fechas, límites, etc.)
5. Hacer clic en "Generar Reporte"

### Características de la Vista Web
- **Interfaz intuitiva:** Tarjetas clicables para cada tipo de reporte
- **Filtros dinámicos:** Fechas configurables con valores por defecto (últimos 30 días)
- **Visualización rica:**
  - Tarjetas de resumen con gradientes de colores
  - Tablas detalladas con hover effects
  - Badges de estado (éxito/advertencia/peligro)
  - Loading states mientras se genera el reporte
  - Empty states cuando no hay datos
- **Navegación fluida:** Botón "Volver" para regresar al menú de reportes

---

## 📊 Ejemplos de Uso API

### Reporte de Ventas
```bash
curl "http://localhost:8000/api/reportes/ventas?fecha_inicio=2026-01-01&fecha_fin=2026-01-31"
```

### Productos Más Vendidos (Top 20)
```bash
curl "http://localhost:8000/api/reportes/productos-mas-vendidos?limite=20"
```

### Inventario Valorizado
```bash
curl "http://localhost:8000/api/reportes/inventario-valorizado"
```

### Cierres de Caja (con filtro de fechas)
```bash
curl "http://localhost:8000/api/reportes/cierres-caja?fecha_inicio=2026-01-01&fecha_fin=2026-01-31"
```

### Reporte de Compras
```bash
curl "http://localhost:8000/api/reportes/compras?fecha_inicio=2026-01-01&fecha_fin=2026-01-31"
```

---

## 🛡️ Seguridad y Permisos

- **Acceso restringido:** Todos los reportes están diseñados para el **rol Admin**
- **Validación de parámetros:** Los endpoints validan fechas y límites
- **Manejo de errores:** Respuestas claras en caso de error
- **SQL Injection:** Protegido mediante parámetros preparados

---

## 📝 Notas Importantes

1. **Fechas:** Formato requerido `YYYY-MM-DD` (ej: 2026-01-15)
2. **Zona horaria:** Las fechas se almacenan en formato local del servidor
3. **Performance:** Los reportes consultan directamente la base de datos sin caché
4. **Datos en tiempo real:** Los reportes reflejan el estado actual de la BD
5. **Empty states:** Si no hay datos, los reportes muestran mensajes informativos apropiados

---

## 🐛 Problemas Corregidos

### ✅ Errores HTML
- **Problema:** Error de sintaxis en la etiqueta `<h2>` de "Cierres de Caja"
- **Solución:** Corregido el cierre duplicado de etiqueta

### ✅ Orden de Columnas en BD
- **Problema:** Columnas `activo` y `codigo_barras` intercambiadas al leer productos
- **Solución:** Corregido el orden en `producto_repository.py`

---

## 🎨 Diseño de la Interfaz

### Paleta de Colores
- **Primario:** #F2B705 (Amarillo/Oro - Admin)
- **Verde:** #2E7D32 (Éxito/Ventas)
- **Azul:** #1976D2 (Información/Inventario)
- **Naranja:** #F57C00 (Advertencia/Stock)
- **Morado:** Gradiente 667eea → 764ba2 (Tarjetas de resumen)

### Componentes Visuales
- **Tarjetas de resumen:** Gradientes con valores destacados
- **Tablas responsivas:** Hover effects y borders sutiles
- **Badges:** Indicadores de estado con colores semánticos
- **Loading states:** Animación de puntos suspensivos
- **Empty states:** Iconos grandes con mensajes amigables

---

## ✨ Próximas Mejoras (Opcionales)

- [ ] Exportar reportes a PDF
- [ ] Exportar reportes a Excel
- [ ] Gráficos visuales (charts.js)
- [ ] Comparación entre períodos
- [ ] Reportes programados por email
- [ ] Dashboard con resumen de todos los reportes
- [ ] Filtros avanzados (por usuario, por producto, etc.)
- [ ] Cache de reportes frecuentes

---

## 📞 Soporte

Si encuentras algún problema con los reportes:

1. Verifica que el servidor esté corriendo
2. Revisa la consola del navegador (F12) para errores de JavaScript
3. Ejecuta `python3 test_reportes.py` para verificar el backend
4. Revisa los logs del servidor para errores de API

---

**Última actualización:** 2026-02-09  
**Estado:** ✅ Todos los reportes funcionando correctamente  
**Versión:** 1.0