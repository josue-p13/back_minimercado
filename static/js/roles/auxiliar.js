document.addEventListener("DOMContentLoaded", () => {
  cargarAlertasStock();
  cargarProveedores();
  cargarComprasRecientes();
  cargarProductos();
});

// ==========================================
// 1. CARGAR ALERTAS DE STOCK BAJO
// ==========================================
async function cargarAlertasStock() {
  const tbody = document.getElementById("tabla-alertas");

  try {
    const response = await fetch("/api/inventario/alertas");
    const resultado = await response.json();

    if (response.ok && resultado.success) {
      const lista = resultado.alertas || [];
      tbody.innerHTML = "";

      if (lista.length === 0) {
        tbody.innerHTML =
          "<tr><td colspan='3'>✅ No hay alertas de stock bajo.</td></tr>";
        return;
      }

      // Mostrar solo las primeras 8 alertas
      const vistaPrevia = lista.slice(0, 8);

      vistaPrevia.forEach((prod) => {
        const tr = document.createElement("tr");
        tr.innerHTML = `
                    <td><strong>${prod.nombre}</strong></td>
                    <td class="low-stock">${prod.stock}</td>
                    <td>${prod.stock_minimo}</td>
                `;
        tbody.appendChild(tr);
      });
    } else {
      tbody.innerHTML =
        "<tr><td colspan='3'>Error al cargar alertas.</td></tr>";
    }
  } catch (error) {
    console.error("Error alertas:", error);
    tbody.innerHTML = "<tr><td colspan='3'>Error de conexión.</td></tr>";
  }
}

// ==========================================
// 2. CARGAR PROVEEDORES
// ==========================================
async function cargarProveedores() {
  const tbody = document.getElementById("tabla-proveedores");

  try {
    const response = await fetch("/api/proveedores");
    const resultado = await response.json();

    if (response.ok && resultado.success) {
      const lista = resultado.proveedores || [];
      tbody.innerHTML = "";

      if (lista.length === 0) {
        tbody.innerHTML =
          "<tr><td colspan='2'>No hay proveedores registrados.</td></tr>";
        return;
      }

      // Mostrar los primeros 8
      const vistaPrevia = lista.slice(0, 8);

      vistaPrevia.forEach((prov) => {
        const tr = document.createElement("tr");
        tr.innerHTML = `
                    <td><strong>${prov.nombre}</strong></td>
                    <td>${prov.telefono || "-"}</td>
                `;
        tbody.appendChild(tr);
      });
    } else {
      tbody.innerHTML =
        "<tr><td colspan='2'>Error al cargar proveedores.</td></tr>";
    }
  } catch (error) {
    console.error("Error proveedores:", error);
    tbody.innerHTML = "<tr><td colspan='2'>Error de conexión.</td></tr>";
  }
}

// ==========================================
// 3. CARGAR COMPRAS RECIENTES
// ==========================================
async function cargarComprasRecientes() {
  const tbody = document.getElementById("tabla-compras-recientes");

  try {
    const response = await fetch("/api/compras");
    const resultado = await response.json();

    if (response.ok && resultado.success) {
      const lista = resultado.compras || [];
      tbody.innerHTML = "";

      if (lista.length === 0) {
        tbody.innerHTML =
          "<tr><td colspan='4'>No hay compras registradas.</td></tr>";
        return;
      }

      // Mostrar solo las 5 más recientes
      const vistaPrevia = lista.slice(0, 5);

      vistaPrevia.forEach((compra) => {
        const fechaObj = new Date(compra.fecha);
        const fechaCorta =
          fechaObj.toLocaleDateString() +
          " " +
          fechaObj.toLocaleTimeString([], {
            hour: "2-digit",
            minute: "2-digit",
          });

        const tr = document.createElement("tr");
        tr.innerHTML = `
                    <td>#${compra.id}</td>
                    <td>${compra.proveedor}</td>
                    <td style="color:#2E7D32; font-weight:bold;">$${compra.total.toFixed(2)}</td>
                    <td style="font-size:0.85em; color:#666;">${fechaCorta}</td>
                `;
        tbody.appendChild(tr);
      });
    } else {
      tbody.innerHTML =
        "<tr><td colspan='4'>Error al cargar compras.</td></tr>";
    }
  } catch (error) {
    console.error("Error compras:", error);
    tbody.innerHTML = "<tr><td colspan='4'>Error de conexión.</td></tr>";
  }
}

// ==========================================
// 4. CARGAR PRODUCTOS
// ==========================================
async function cargarProductos() {
  const tbody = document.getElementById("tabla-productos");

  try {
    const response = await fetch("/api/inventario/productos");
    const resultado = await response.json();

    if (response.ok && resultado.success) {
      const lista =
        resultado.productos || resultado.data || resultado.products || [];

      tbody.innerHTML = "";

      if (lista.length === 0) {
        tbody.innerHTML =
          "<tr><td colspan='3'>No hay productos registrados.</td></tr>";
        return;
      }

      // Mostrar solo los primeros 8
      const vistaPrevia = lista.slice(0, 8);

      vistaPrevia.forEach((prod) => {
        const stock = prod.stock || 0;
        const stockMin = prod.stock_minimo || 0;
        const precio = prod.precio || 0;

        const claseStock = stock <= stockMin ? "low-stock" : "";

        const tr = document.createElement("tr");
        tr.innerHTML = `
                    <td>${prod.nombre}</td>
                    <td>$${parseFloat(precio).toFixed(2)}</td>
                    <td class="${claseStock}">${stock}</td>
                `;
        tbody.appendChild(tr);
      });
    } else {
      tbody.innerHTML =
        "<tr><td colspan='3'>Error al cargar productos.</td></tr>";
    }
  } catch (error) {
    console.error("Error productos:", error);
    tbody.innerHTML = "<tr><td colspan='3'>Error de conexión.</td></tr>";
  }
}
