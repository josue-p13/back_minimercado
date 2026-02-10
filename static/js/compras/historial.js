// ==========================================
// VARIABLES GLOBALES
// ==========================================
let comprasCompletas = [];
let proveedores = [];

// ==========================================
// INICIALIZACIÓN
// ==========================================
document.addEventListener("DOMContentLoaded", () => {
  cargarProveedores();
  cargarCompras();
  configurarFechasDefecto();
});

// ==========================================
// CONFIGURAR FECHAS POR DEFECTO
// ==========================================
function configurarFechasDefecto() {
  const hoy = new Date();
  const hace30Dias = new Date();
  hace30Dias.setDate(hoy.getDate() - 30);

  document.getElementById("fecha-inicio").value = hace30Dias
    .toISOString()
    .split("T")[0];
  document.getElementById("fecha-fin").value = hoy.toISOString().split("T")[0];
}

// ==========================================
// CARGAR PROVEEDORES PARA FILTRO
// ==========================================
async function cargarProveedores() {
  try {
    const response = await fetch("/api/proveedores");
    const resultado = await response.json();

    if (response.ok && resultado.success) {
      proveedores = resultado.proveedores || [];

      const select = document.getElementById("filtro-proveedor");
      proveedores.forEach((proveedor) => {
        const option = document.createElement("option");
        option.value = proveedor.id;
        option.textContent = proveedor.nombre;
        select.appendChild(option);
      });
    }
  } catch (error) {
    console.error("Error al cargar proveedores:", error);
  }
}

// ==========================================
// CARGAR COMPRAS
// ==========================================
async function cargarCompras() {
  const tbody = document.getElementById("tabla-compras");
  tbody.innerHTML = `
    <tr>
      <td colspan="7" style="text-align: center; padding: 40px;">
        <div style="color: #999;">Cargando compras...</div>
      </td>
    </tr>
  `;

  try {
    const response = await fetch("/api/compras");
    const resultado = await response.json();

    if (response.ok && resultado.success) {
      comprasCompletas = resultado.compras || [];
      renderizarCompras(comprasCompletas);
    } else {
      tbody.innerHTML = `
        <tr>
          <td colspan="7" style="text-align: center; padding: 40px; color: red;">
            Error al cargar compras: ${resultado.message}
          </td>
        </tr>
      `;
    }
  } catch (error) {
    console.error("Error al cargar compras:", error);
    tbody.innerHTML = `
      <tr>
        <td colspan="7" style="text-align: center; padding: 40px; color: red;">
          Error de conexión
        </td>
      </tr>
    `;
  }
}

// ==========================================
// RENDERIZAR COMPRAS EN TABLA
// ==========================================
function renderizarCompras(listaCompras) {
  const tbody = document.getElementById("tabla-compras");

  if (listaCompras.length === 0) {
    tbody.innerHTML = `
      <tr>
        <td colspan="7">
          <div class="empty-state">
            <i>📦</i>
            <h3>No hay compras registradas</h3>
            <p>Aún no se han realizado compras con los filtros seleccionados.</p>
            <a href="/auxiliar/compras" style="color: #2E7D32; font-weight: 600; text-decoration: none;">
              + Registrar Primera Compra
            </a>
          </div>
        </td>
      </tr>
    `;
    return;
  }

  tbody.innerHTML = "";

  listaCompras.forEach((compra) => {
    const tr = document.createElement("tr");

    const fechaObj = new Date(compra.fecha);
    const fechaFormato = fechaObj.toLocaleDateString() + " " + fechaObj.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });

    tr.innerHTML = `
      <td><strong>#${compra.id}</strong></td>
      <td>${fechaFormato}</td>
      <td><strong>${compra.proveedor}</strong></td>
      <td class="total-compra">$${parseFloat(compra.total).toFixed(2)}</td>
      <td>${compra.usuario || "-"}</td>
      <td>${compra.observaciones || "-"}</td>
      <td>
        <button class="btn-ver" onclick="verDetalle(${compra.id})">
          Ver Detalle
        </button>
      </td>
    `;

    tbody.appendChild(tr);
  });
}

// ==========================================
// APLICAR FILTROS
// ==========================================
function aplicarFiltros() {
  const fechaInicio = document.getElementById("fecha-inicio").value;
  const fechaFin = document.getElementById("fecha-fin").value;
  const proveedorId = document.getElementById("filtro-proveedor").value;

  let comprasFiltradas = [...comprasCompletas];

  // Filtrar por fechas
  if (fechaInicio && fechaFin) {
    comprasFiltradas = comprasFiltradas.filter((compra) => {
      const fechaCompra = compra.fecha.split(" ")[0]; // Solo la fecha (yyyy-mm-dd)
      return fechaCompra >= fechaInicio && fechaCompra <= fechaFin;
    });
  }

  // Filtrar por proveedor
  if (proveedorId) {
    const proveedor = proveedores.find((p) => p.id == proveedorId);
    if (proveedor) {
      comprasFiltradas = comprasFiltradas.filter(
        (compra) => compra.proveedor === proveedor.nombre
      );
    }
  }

  renderizarCompras(comprasFiltradas);
}

// ==========================================
// VER DETALLE DE COMPRA
// ==========================================
async function verDetalle(compraId) {
  try {
    const response = await fetch(`/api/compras/${compraId}`);
    const resultado = await response.json();

    if (response.ok && resultado.success) {
      const compra = resultado.compra;
      mostrarModal(compra);
    } else {
      alert("Error al cargar detalle de la compra");
    }
  } catch (error) {
    console.error("Error al cargar detalle:", error);
    alert("Error de conexión");
  }
}

// ==========================================
// MOSTRAR MODAL CON DETALLE
// ==========================================
function mostrarModal(compra) {
  // Llenar información básica
  document.getElementById("modal-compra-id").textContent = compra.id;

  const fechaObj = new Date(compra.fecha);
  document.getElementById("modal-fecha").textContent =
    fechaObj.toLocaleDateString() +
    " " +
    fechaObj.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });

  document.getElementById("modal-proveedor").textContent =
    compra.proveedor_nombre || "N/A";
  document.getElementById("modal-usuario").textContent =
    compra.usuario || "N/A";
  document.getElementById("modal-observaciones").textContent =
    compra.observaciones || "Sin observaciones";
  document.getElementById("modal-total").textContent = parseFloat(
    compra.total
  ).toFixed(2);

  // Llenar items
  const tbodyItems = document.getElementById("modal-items");
  tbodyItems.innerHTML = "";

  compra.items.forEach((item) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td><strong>${item.producto}</strong></td>
      <td>${item.cantidad}</td>
      <td>$${parseFloat(item.precio_unitario).toFixed(2)}</td>
      <td>$${parseFloat(item.subtotal).toFixed(2)}</td>
    `;
    tbodyItems.appendChild(tr);
  });

  // Mostrar modal
  document.getElementById("modalDetalle").style.display = "block";
}

// ==========================================
// CERRAR MODAL
// ==========================================
function cerrarModal() {
  document.getElementById("modalDetalle").style.display = "none";
}

// Cerrar modal al hacer clic fuera de él
window.onclick = function (event) {
  const modal = document.getElementById("modalDetalle");
  if (event.target === modal) {
    cerrarModal();
  }
};
