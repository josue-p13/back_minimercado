// ==========================================
// VARIABLES GLOBALES
// ==========================================
let reporteActual = null;

// ==========================================
// INICIALIZACIÓN
// ==========================================
document.addEventListener("DOMContentLoaded", () => {
  configurarFechasDefecto();
});

// ==========================================
// CONFIGURAR FECHAS POR DEFECTO
// ==========================================
function configurarFechasDefecto() {
  const hoy = new Date();
  const hace30Dias = new Date();
  hace30Dias.setDate(hoy.getDate() - 30);

  const fechaInicioStr = hace30Dias.toISOString().split("T")[0];
  const fechaFinStr = hoy.toISOString().split("T")[0];

  // Ventas
  if (document.getElementById("ventas-fecha-inicio")) {
    document.getElementById("ventas-fecha-inicio").value = fechaInicioStr;
    document.getElementById("ventas-fecha-fin").value = fechaFinStr;
  }

  // Compras
  if (document.getElementById("compras-fecha-inicio")) {
    document.getElementById("compras-fecha-inicio").value = fechaInicioStr;
    document.getElementById("compras-fecha-fin").value = fechaFinStr;
  }
}

// ==========================================
// MOSTRAR REPORTE
// ==========================================
function mostrarReporte(tipo) {
  // Ocultar menú
  document.getElementById("menu-reportes").style.display = "none";

  // Ocultar todos los reportes
  document.querySelectorAll(".reporte-section").forEach((section) => {
    section.classList.remove("active");
  });

  // Mostrar el reporte seleccionado
  reporteActual = tipo;
  document.getElementById(`reporte-${tipo}`).classList.add("active");
}

// ==========================================
// VOLVER AL MENÚ
// ==========================================
function volverMenu() {
  document.querySelectorAll(".reporte-section").forEach((section) => {
    section.classList.remove("active");
  });
  document.getElementById("menu-reportes").style.display = "block";
  reporteActual = null;
}

// ==========================================
// GENERAR REPORTE DE VENTAS
// ==========================================
async function generarReporteVentas() {
  const fechaInicio = document.getElementById("ventas-fecha-inicio").value;
  const fechaFin = document.getElementById("ventas-fecha-fin").value;
  const contenedor = document.getElementById("contenido-ventas");

  if (!fechaInicio || !fechaFin) {
    alert("Por favor, seleccione ambas fechas");
    return;
  }

  contenedor.innerHTML = '<div class="loading">Generando reporte</div>';

  try {
    const response = await fetch(
      `/api/reportes/ventas?fecha_inicio=${fechaInicio}&fecha_fin=${fechaFin}`
    );
    const resultado = await response.json();

    if (response.ok && resultado.success) {
      const reporte = resultado.reporte;
      renderizarReporteVentas(reporte, contenedor);
    } else {
      contenedor.innerHTML = `<div class="empty-state"><span class="icon">❌</span><p>Error: ${resultado.message}</p></div>`;
    }
  } catch (error) {
    console.error("Error al generar reporte:", error);
    contenedor.innerHTML =
      '<div class="empty-state"><span class="icon">❌</span><p>Error de conexión</p></div>';
  }
}

// ==========================================
// RENDERIZAR REPORTE DE VENTAS
// ==========================================
function renderizarReporteVentas(reporte, contenedor) {
  const { resumen, ventas, por_metodo_pago } = reporte;

  let html = `
    <div class="resumen-cards">
      <div class="resumen-card verde">
        <h4>Total Vendido</h4>
        <div class="valor">$${resumen.total_vendido.toFixed(2)}</div>
      </div>
      <div class="resumen-card azul">
        <h4>Número de Ventas</h4>
        <div class="valor">${resumen.total_ventas}</div>
      </div>
      <div class="resumen-card naranja">
        <h4>Promedio por Venta</h4>
        <div class="valor">$${resumen.promedio_venta.toFixed(2)}</div>
      </div>
      <div class="resumen-card">
        <h4>Venta Máxima</h4>
        <div class="valor">$${resumen.venta_maxima.toFixed(2)}</div>
      </div>
    </div>

    <h3>Ventas por Método de Pago</h3>
    <table class="tabla-reporte">
      <thead>
        <tr>
          <th>Método</th>
          <th>Cantidad</th>
          <th>Total</th>
        </tr>
      </thead>
      <tbody>
  `;

  por_metodo_pago.forEach((metodo) => {
    html += `
      <tr>
        <td><strong>${metodo.metodo || "Sin especificar"}</strong></td>
        <td>${metodo.cantidad}</td>
        <td style="color: #2E7D32; font-weight: bold;">$${metodo.total.toFixed(2)}</td>
      </tr>
    `;
  });

  html += `
      </tbody>
    </table>

    <h3>Detalle de Ventas</h3>
    <table class="tabla-reporte">
      <thead>
        <tr>
          <th>ID</th>
          <th>Fecha</th>
          <th>Cliente</th>
          <th>Total</th>
          <th>Método Pago</th>
          <th>Vendedor</th>
        </tr>
      </thead>
      <tbody>
  `;

  if (ventas.length === 0) {
    html += `
      <tr>
        <td colspan="6" style="text-align: center; padding: 30px; color: #999;">
          No hay ventas en el período seleccionado
        </td>
      </tr>
    `;
  } else {
    ventas.forEach((venta) => {
      const fecha = new Date(venta.fecha);
      const fechaFormato =
        fecha.toLocaleDateString() +
        " " +
        fecha.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });

      html += `
        <tr>
          <td>#${venta.id}</td>
          <td>${fechaFormato}</td>
          <td>${venta.cliente}</td>
          <td style="color: #2E7D32; font-weight: bold;">$${venta.total.toFixed(2)}</td>
          <td>${venta.metodo_pago || "-"}</td>
          <td>${venta.vendedor || "-"}</td>
        </tr>
      `;
    });
  }

  html += `
      </tbody>
    </table>
  `;

  contenedor.innerHTML = html;
}

// ==========================================
// GENERAR REPORTE DE PRODUCTOS MÁS VENDIDOS
// ==========================================
async function generarReporteProductosVendidos() {
  const limite = document.getElementById("limite-productos").value;
  const contenedor = document.getElementById("contenido-productos-vendidos");

  contenedor.innerHTML = '<div class="loading">Generando reporte</div>';

  try {
    const response = await fetch(
      `/api/reportes/productos-mas-vendidos?limite=${limite}`
    );
    const resultado = await response.json();

    if (response.ok && resultado.success) {
      renderizarReporteProductosVendidos(resultado.productos, contenedor);
    } else {
      contenedor.innerHTML = `<div class="empty-state"><span class="icon">❌</span><p>Error: ${resultado.message}</p></div>`;
    }
  } catch (error) {
    console.error("Error al generar reporte:", error);
    contenedor.innerHTML =
      '<div class="empty-state"><span class="icon">❌</span><p>Error de conexión</p></div>';
  }
}

// ==========================================
// RENDERIZAR PRODUCTOS MÁS VENDIDOS
// ==========================================
function renderizarReporteProductosVendidos(productos, contenedor) {
  if (productos.length === 0) {
    contenedor.innerHTML = `
      <div class="empty-state">
        <span class="icon">📦</span>
        <p>No hay datos de ventas de productos</p>
      </div>
    `;
    return;
  }

  let html = `
    <h3>Top ${productos.length} Productos Más Vendidos</h3>
    <table class="tabla-reporte">
      <thead>
        <tr>
          <th>#</th>
          <th>Producto</th>
          <th>Precio</th>
          <th>Stock Actual</th>
          <th>Unidades Vendidas</th>
          <th>Ingresos Generados</th>
          <th>N° Ventas</th>
        </tr>
      </thead>
      <tbody>
  `;

  productos.forEach((producto, index) => {
    const stockClass =
      producto.stock_actual <= 5 ? "badge danger" : "badge success";

    html += `
      <tr>
        <td><strong>${index + 1}</strong></td>
        <td><strong>${producto.nombre}</strong></td>
        <td>$${producto.precio.toFixed(2)}</td>
        <td><span class="${stockClass}">${producto.stock_actual}</span></td>
        <td style="color: #1976D2; font-weight: bold;">${producto.total_vendido}</td>
        <td style="color: #2E7D32; font-weight: bold;">$${producto.ingresos_generados.toFixed(2)}</td>
        <td>${producto.num_ventas}</td>
      </tr>
    `;
  });

  html += `
      </tbody>
    </table>
  `;

  contenedor.innerHTML = html;
}

// ==========================================
// GENERAR REPORTE DE INVENTARIO VALORIZADO
// ==========================================
async function generarReporteInventario() {
  const contenedor = document.getElementById("contenido-inventario");

  contenedor.innerHTML = '<div class="loading">Generando reporte</div>';

  try {
    const response = await fetch("/api/reportes/inventario-valorizado");
    const resultado = await response.json();

    if (response.ok && resultado.success) {
      renderizarReporteInventario(resultado.reporte, contenedor);
    } else {
      contenedor.innerHTML = `<div class="empty-state"><span class="icon">❌</span><p>Error: ${resultado.message}</p></div>`;
    }
  } catch (error) {
    console.error("Error al generar reporte:", error);
    contenedor.innerHTML =
      '<div class="empty-state"><span class="icon">❌</span><p>Error de conexión</p></div>';
  }
}

// ==========================================
// RENDERIZAR INVENTARIO VALORIZADO
// ==========================================
function renderizarReporteInventario(reporte, contenedor) {
  const { resumen, productos } = reporte;

  let html = `
    <div class="resumen-cards">
      <div class="resumen-card verde">
        <h4>Valor Total Inventario</h4>
        <div class="valor">$${resumen.valor_total_inventario.toFixed(2)}</div>
      </div>
      <div class="resumen-card azul">
        <h4>Total Productos</h4>
        <div class="valor">${resumen.total_productos}</div>
      </div>
      <div class="resumen-card naranja">
        <h4>Total Unidades</h4>
        <div class="valor">${resumen.total_unidades}</div>
      </div>
      <div class="resumen-card" style="background: linear-gradient(135deg, #D32F2F 0%, #B71C1C 100%);">
        <h4>Productos con Stock Bajo</h4>
        <div class="valor">${resumen.productos_bajo_stock}</div>
      </div>
    </div>

    <h3>Detalle de Inventario</h3>
    <table class="tabla-reporte">
      <thead>
        <tr>
          <th>Producto</th>
          <th>Proveedor</th>
          <th>Precio Unit.</th>
          <th>Stock</th>
          <th>Stock Mínimo</th>
          <th>Valor en Stock</th>
          <th>Estado</th>
        </tr>
      </thead>
      <tbody>
  `;

  productos.forEach((producto) => {
    let estadoBadge = "";
    if (producto.estado_stock === "Bajo") {
      estadoBadge = "badge danger";
    } else if (producto.estado_stock === "Medio") {
      estadoBadge = "badge warning";
    } else {
      estadoBadge = "badge success";
    }

    html += `
      <tr>
        <td><strong>${producto.nombre}</strong></td>
        <td>${producto.proveedor}</td>
        <td>$${producto.precio.toFixed(2)}</td>
        <td>${producto.stock}</td>
        <td>${producto.stock_minimo}</td>
        <td style="color: #2E7D32; font-weight: bold;">$${producto.valor_stock.toFixed(2)}</td>
        <td><span class="${estadoBadge}">${producto.estado_stock}</span></td>
      </tr>
    `;
  });

  html += `
      </tbody>
    </table>
  `;

  contenedor.innerHTML = html;
}

// ==========================================
// GENERAR REPORTE DE CIERRES DE CAJA
// ==========================================
async function generarReporteCierres() {
  const fechaInicio = document.getElementById("caja-fecha-inicio").value;
  const fechaFin = document.getElementById("caja-fecha-fin").value;
  const contenedor = document.getElementById("contenido-cierres");

  contenedor.innerHTML = '<div class="loading">Generando reporte</div>';

  try {
    let url = "/api/reportes/cierres-caja";
    if (fechaInicio && fechaFin) {
      url += `?fecha_inicio=${fechaInicio}&fecha_fin=${fechaFin}`;
    }

    const response = await fetch(url);
    const resultado = await response.json();

    if (response.ok && resultado.success) {
      renderizarReporteCierres(resultado.cierres, contenedor);
    } else {
      contenedor.innerHTML = `<div class="empty-state"><span class="icon">❌</span><p>Error: ${resultado.message}</p></div>`;
    }
  } catch (error) {
    console.error("Error al generar reporte:", error);
    contenedor.innerHTML =
      '<div class="empty-state"><span class="icon">❌</span><p>Error de conexión</p></div>';
  }
}

// ==========================================
// RENDERIZAR CIERRES DE CAJA
// ==========================================
function renderizarReporteCierres(cierres, contenedor) {
  if (cierres.length === 0) {
    contenedor.innerHTML = `
      <div class="empty-state">
        <span class="icon">💵</span>
        <p>No hay cierres de caja registrados</p>
      </div>
    `;
    return;
  }

  let html = `
    <h3>Historial de Cierres de Caja</h3>
    <table class="tabla-reporte">
      <thead>
        <tr>
          <th>ID</th>
          <th>Usuario</th>
          <th>Apertura</th>
          <th>Cierre</th>
          <th>Monto Inicial</th>
          <th>Monto Final</th>
          <th>Total Ventas</th>
          <th>Monto Esperado</th>
          <th>Diferencia</th>
          <th>Estado</th>
        </tr>
      </thead>
      <tbody>
  `;

  cierres.forEach((caja) => {
    const fechaApertura = caja.fecha_apertura
      ? new Date(caja.fecha_apertura).toLocaleString()
      : "-";
    const fechaCierre = caja.fecha_cierre
      ? new Date(caja.fecha_cierre).toLocaleString()
      : "En curso";

    let estadoBadge = "";
    let estadoTexto = "";

    if (caja.estado === "Abierta") {
      estadoBadge = "badge warning";
      estadoTexto = "Abierta";
    } else if (caja.cuadre_correcto) {
      estadoBadge = "badge success";
      estadoTexto = "✓ Cuadrado";
    } else if (caja.cuadre_correcto === false) {
      estadoBadge = "badge danger";
      estadoTexto = "✗ Descuadrado";
    }

    const diferenciaColor =
      caja.diferencia_cuadre > 0
        ? "#2E7D32"
        : caja.diferencia_cuadre < 0
        ? "#D32F2F"
        : "#666";

    html += `
      <tr>
        <td>#${caja.id}</td>
        <td>${caja.usuario || "-"}</td>
        <td style="font-size: 0.85rem;">${fechaApertura}</td>
        <td style="font-size: 0.85rem;">${fechaCierre}</td>
        <td>$${caja.monto_inicial.toFixed(2)}</td>
        <td>$${caja.monto_final ? caja.monto_final.toFixed(2) : "-"}</td>
        <td style="color: #1976D2; font-weight: bold;">$${caja.total_ventas.toFixed(2)}</td>
        <td>$${caja.monto_esperado.toFixed(2)}</td>
        <td style="color: ${diferenciaColor}; font-weight: bold;">
          ${caja.diferencia_cuadre >= 0 ? "+" : ""}$${caja.diferencia_cuadre.toFixed(2)}
        </td>
        <td><span class="${estadoBadge}">${estadoTexto}</span></td>
      </tr>
    `;
  });

  html += `
      </tbody>
    </table>
  `;

  contenedor.innerHTML = html;
}

// ==========================================
// GENERAR REPORTE DE COMPRAS
// ==========================================
async function generarReporteCompras() {
  const fechaInicio = document.getElementById("compras-fecha-inicio").value;
  const fechaFin = document.getElementById("compras-fecha-fin").value;
  const contenedor = document.getElementById("contenido-compras");

  if (!fechaInicio || !fechaFin) {
    alert("Por favor, seleccione ambas fechas");
    return;
  }

  contenedor.innerHTML = '<div class="loading">Generando reporte</div>';

  try {
    const response = await fetch(
      `/api/reportes/compras?fecha_inicio=${fechaInicio}&fecha_fin=${fechaFin}`
    );
    const resultado = await response.json();

    if (response.ok && resultado.success) {
      renderizarReporteCompras(resultado.reporte, contenedor);
    } else {
      contenedor.innerHTML = `<div class="empty-state"><span class="icon">❌</span><p>Error: ${resultado.message}</p></div>`;
    }
  } catch (error) {
    console.error("Error al generar reporte:", error);
    contenedor.innerHTML =
      '<div class="empty-state"><span class="icon">❌</span><p>Error de conexión</p></div>';
  }
}

// ==========================================
// RENDERIZAR REPORTE DE COMPRAS
// ==========================================
function renderizarReporteCompras(reporte, contenedor) {
  const { resumen, compras, por_proveedor } = reporte;

  let html = `
    <div class="resumen-cards">
      <div class="resumen-card" style="background: linear-gradient(135deg, #D32F2F 0%, #B71C1C 100%);">
        <h4>Total Gastado</h4>
        <div class="valor">$${resumen.total_gastado.toFixed(2)}</div>
      </div>
      <div class="resumen-card azul">
        <h4>Número de Compras</h4>
        <div class="valor">${resumen.total_compras}</div>
      </div>
      <div class="resumen-card naranja">
        <h4>Promedio por Compra</h4>
        <div class="valor">$${resumen.promedio_compra.toFixed(2)}</div>
      </div>
    </div>

    <h3>Compras por Proveedor</h3>
    <table class="tabla-reporte">
      <thead>
        <tr>
          <th>Proveedor</th>
          <th>Cantidad de Compras</th>
          <th>Total Gastado</th>
        </tr>
      </thead>
      <tbody>
  `;

  if (por_proveedor.length === 0) {
    html += `
      <tr>
        <td colspan="3" style="text-align: center; padding: 20px; color: #999;">
          No hay compras por proveedor
        </td>
      </tr>
    `;
  } else {
    por_proveedor.forEach((prov) => {
      html += `
        <tr>
          <td><strong>${prov.proveedor || "Sin proveedor"}</strong></td>
          <td>${prov.cantidad}</td>
          <td style="color: #D32F2F; font-weight: bold;">$${prov.total.toFixed(2)}</td>
        </tr>
      `;
    });
  }

  html += `
      </tbody>
    </table>

    <h3>Detalle de Compras</h3>
    <table class="tabla-reporte">
      <thead>
        <tr>
          <th>ID</th>
          <th>Fecha</th>
          <th>Proveedor</th>
          <th>Total</th>
          <th>Usuario</th>
          <th>Observaciones</th>
        </tr>
      </thead>
      <tbody>
  `;

  if (compras.length === 0) {
    html += `
      <tr>
        <td colspan="6" style="text-align: center; padding: 30px; color: #999;">
          No hay compras en el período seleccionado
        </td>
      </tr>
    `;
  } else {
    compras.forEach((compra) => {
      const fecha = new Date(compra.fecha);
      const fechaFormato =
        fecha.toLocaleDateString() +
        " " +
        fecha.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });

      html += `
        <tr>
          <td>#${compra.id}</td>
          <td>${fechaFormato}</td>
          <td><strong>${compra.proveedor || "-"}</strong></td>
          <td style="color: #D32F2F; font-weight: bold;">$${compra.total.toFixed(2)}</td>
          <td>${compra.usuario || "-"}</td>
          <td>${compra.observaciones || "-"}</td>
        </tr>
      `;
    });
  }

  html += `
      </tbody>
    </table>
  `;

  contenedor.innerHTML = html;
}
