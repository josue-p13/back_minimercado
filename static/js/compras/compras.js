// ==========================================
// VARIABLES GLOBALES
// ==========================================
let productos = [];
let proveedores = [];
let carritoCompra = [];
const usuario_id = 1; // ID temporal del usuario (idealmente desde el token)

// ==========================================
// INICIALIZACIÓN
// ==========================================
document.addEventListener("DOMContentLoaded", () => {
  cargarProductos();
  cargarProveedores();
  configurarBuscador();
  configurarFinalizarCompra();
});

// ==========================================
// CARGAR PRODUCTOS
// ==========================================
async function cargarProductos() {
  const productList = document.getElementById("product-list");
  productList.innerHTML = "<p style='text-align:center; color:#999;'>Cargando productos...</p>";

  try {
    const response = await fetch("/api/inventario/productos");
    const resultado = await response.json();

    if (response.ok && resultado.success) {
      productos = resultado.productos || resultado.data || [];
      renderizarProductos(productos);
    } else {
      productList.innerHTML = "<p style='color:red;'>Error al cargar productos.</p>";
    }
  } catch (error) {
    console.error("Error al cargar productos:", error);
    productList.innerHTML = "<p style='color:red;'>Error de conexión.</p>";
  }
}

// ==========================================
// RENDERIZAR PRODUCTOS
// ==========================================
function renderizarProductos(listaProductos) {
  const productList = document.getElementById("product-list");

  if (listaProductos.length === 0) {
    productList.innerHTML = "<p style='text-align:center; color:#999;'>No se encontraron productos.</p>";
    return;
  }

  productList.innerHTML = "";

  listaProductos.forEach((producto) => {
    const card = document.createElement("div");
    card.className = "product-card";

    const stockClass = producto.stock <= producto.stock_minimo ? "low-stock" : "";

    card.innerHTML = `
      <strong>${producto.nombre}</strong>
      <span class="product-price">$${parseFloat(producto.precio).toFixed(2)}</span>
      <span class="product-stock ${stockClass}">Stock: ${producto.stock}</span>
      ${producto.codigo_barras ? `<small style="color:#999;">${producto.codigo_barras}</small>` : ""}
    `;

    card.onclick = () => agregarAlCarrito(producto);
    productList.appendChild(card);
  });
}

// ==========================================
// CONFIGURAR BUSCADOR
// ==========================================
function configurarBuscador() {
  const input = document.getElementById("buscar-producto");

  input.addEventListener("input", (e) => {
    const query = e.target.value.toLowerCase().trim();

    if (query === "") {
      renderizarProductos(productos);
      return;
    }

    const filtrados = productos.filter(
      (p) =>
        p.nombre.toLowerCase().includes(query) ||
        (p.codigo_barras && p.codigo_barras.toLowerCase().includes(query))
    );

    renderizarProductos(filtrados);
  });
}

// ==========================================
// CARGAR PROVEEDORES
// ==========================================
async function cargarProveedores() {
  const select = document.getElementById("proveedor-select");

  try {
    const response = await fetch("/api/proveedores");
    const resultado = await response.json();

    if (response.ok && resultado.success) {
      proveedores = resultado.proveedores || [];

      proveedores.forEach((proveedor) => {
        const option = document.createElement("option");
        option.value = proveedor.id;
        option.textContent = proveedor.nombre;
        select.appendChild(option);
      });
    } else {
      alert("Error al cargar proveedores");
    }
  } catch (error) {
    console.error("Error al cargar proveedores:", error);
    alert("Error de conexión al cargar proveedores");
  }
}

// ==========================================
// AGREGAR PRODUCTO AL CARRITO
// ==========================================
function agregarAlCarrito(producto) {
  // Verificar si el producto ya está en el carrito
  const existe = carritoCompra.find((item) => item.producto_id === producto.id);

  if (existe) {
    existe.cantidad++;
  } else {
    carritoCompra.push({
      producto_id: producto.id,
      nombre: producto.nombre,
      cantidad: 1,
      precio_unitario: producto.precio, // Precio sugerido (puede editarse)
      subtotal: producto.precio,
    });
  }

  renderizarCarrito();
}

// ==========================================
// RENDERIZAR CARRITO
// ==========================================
function renderizarCarrito() {
  const tbody = document.getElementById("compra-items");

  if (carritoCompra.length === 0) {
    tbody.innerHTML = `
      <tr>
        <td colspan="5" style="text-align: center; color: #999;">
          Carrito vacío
        </td>
      </tr>
    `;
    actualizarTotal();
    return;
  }

  tbody.innerHTML = "";

  carritoCompra.forEach((item, index) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td><strong>${item.nombre}</strong></td>
      <td>
        <input type="number" class="item-qty" value="${item.cantidad}" min="1"
               onchange="actualizarCantidad(${index}, this.value)">
      </td>
      <td>
        $<input type="number" class="item-price-input" value="${item.precio_unitario}" min="0" step="0.01"
               onchange="actualizarPrecio(${index}, this.value)">
      </td>
      <td>$${item.subtotal.toFixed(2)}</td>
      <td>
        <button class="btn-remove" onclick="eliminarItem(${index})">✕</button>
      </td>
    `;
    tbody.appendChild(tr);
  });

  actualizarTotal();
}

// ==========================================
// ACTUALIZAR CANTIDAD
// ==========================================
function actualizarCantidad(index, nuevaCantidad) {
  const cantidad = parseInt(nuevaCantidad);
  if (cantidad > 0) {
    carritoCompra[index].cantidad = cantidad;
    carritoCompra[index].subtotal = cantidad * carritoCompra[index].precio_unitario;
    renderizarCarrito();
  }
}

// ==========================================
// ACTUALIZAR PRECIO
// ==========================================
function actualizarPrecio(index, nuevoPrecio) {
  const precio = parseFloat(nuevoPrecio);
  if (precio >= 0) {
    carritoCompra[index].precio_unitario = precio;
    carritoCompra[index].subtotal = carritoCompra[index].cantidad * precio;
    renderizarCarrito();
  }
}

// ==========================================
// ELIMINAR ITEM DEL CARRITO
// ==========================================
function eliminarItem(index) {
  carritoCompra.splice(index, 1);
  renderizarCarrito();
}

// ==========================================
// ACTUALIZAR TOTAL
// ==========================================
function actualizarTotal() {
  const total = carritoCompra.reduce((sum, item) => sum + item.subtotal, 0);
  document.getElementById("total-compra").textContent = `$${total.toFixed(2)}`;

  // Habilitar/deshabilitar botón
  const btnFinalizar = document.getElementById("btn-finalizar");
  const proveedorSelect = document.getElementById("proveedor-select");

  if (carritoCompra.length > 0 && proveedorSelect.value !== "") {
    btnFinalizar.disabled = false;
  } else {
    btnFinalizar.disabled = true;
  }
}

// ==========================================
// CONFIGURAR BOTÓN FINALIZAR COMPRA
// ==========================================
function configurarFinalizarCompra() {
  const btnFinalizar = document.getElementById("btn-finalizar");
  const proveedorSelect = document.getElementById("proveedor-select");

  // Actualizar estado del botón cuando cambia el proveedor
  proveedorSelect.addEventListener("change", actualizarTotal);

  btnFinalizar.addEventListener("click", async () => {
    const proveedorId = parseInt(proveedorSelect.value);
    const observaciones = document.getElementById("observaciones").value.trim();

    if (!proveedorId) {
      alert("Por favor, seleccione un proveedor");
      return;
    }

    if (carritoCompra.length === 0) {
      alert("El carrito está vacío");
      return;
    }

    // Validar que todos los items tengan cantidad y precio válidos
    for (let item of carritoCompra) {
      if (item.cantidad <= 0) {
        alert(`La cantidad del producto "${item.nombre}" debe ser mayor a 0`);
        return;
      }
      if (item.precio_unitario <= 0) {
        alert(`El precio del producto "${item.nombre}" debe ser mayor a 0`);
        return;
      }
    }

    // Confirmar compra
    const total = carritoCompra.reduce((sum, item) => sum + item.subtotal, 0);
    const proveedor = proveedores.find(p => p.id === proveedorId);

    if (!confirm(`¿Confirmar compra a "${proveedor.nombre}" por $${total.toFixed(2)}?`)) {
      return;
    }

    // Deshabilitar botón mientras se procesa
    btnFinalizar.disabled = true;
    btnFinalizar.textContent = "Procesando...";

    try {
      const compraData = {
        items: carritoCompra.map(item => ({
          producto_id: item.producto_id,
          cantidad: item.cantidad,
          precio_unitario: item.precio_unitario
        })),
        fk_proveedor: proveedorId,
        fk_usuario: usuario_id,
        observaciones: observaciones || null
      };

      const response = await fetch("/api/compras", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(compraData),
      });

      const resultado = await response.json();

      if (response.ok && resultado.success) {
        alert(`✅ Compra registrada correctamente!\nID: ${resultado.compra_id}\nTotal: $${resultado.total.toFixed(2)}`);

        // Limpiar carrito
        carritoCompra = [];
        renderizarCarrito();

        // Limpiar formulario
        proveedorSelect.value = "";
        document.getElementById("observaciones").value = "";

        // Recargar productos (para actualizar stock)
        cargarProductos();

        // Preguntar si desea ver el historial
        if (confirm("¿Desea ver el historial de compras?")) {
          window.location.href = "/auxiliar/historial-compras";
        }
      } else {
        alert(`❌ Error: ${resultado.message}`);
        btnFinalizar.disabled = false;
        btnFinalizar.textContent = "Registrar Compra";
      }
    } catch (error) {
      console.error("Error al registrar compra:", error);
      alert("❌ Error de conexión al registrar la compra");
      btnFinalizar.disabled = false;
      btnFinalizar.textContent = "Registrar Compra";
    }
  });
}
