from datetime import datetime

from app.models.compra import Compra
from app.repositories.compra_repository import CompraRepository
from app.repositories.producto_repository import ProductoRepository
from app.repositories.proveedor_repository import ProveedorRepository


class CompraService:
    @staticmethod
    def realizar_compra(items_request, fk_proveedor, fk_usuario, observaciones=None):
        """
        Procesa una compra a un proveedor
        - Valida productos
        - Calcula total
        - Actualiza stock automáticamente
        - Registra la compra
        """
        # 1. Validar que el proveedor existe
        proveedor = ProveedorRepository.obtener_por_id(fk_proveedor)
        if not proveedor:
            raise Exception(f"Proveedor ID {fk_proveedor} no encontrado")

        total_compra = 0
        items_procesados = []

        # 2. Procesar items
        for item in items_request:
            prod_id = item.producto_id
            cantidad = item.cantidad
            precio_unitario = item.precio_unitario

            # Validar que el producto existe
            producto = ProductoRepository.obtener_por_id(prod_id)
            if not producto:
                raise Exception(f"Producto ID {prod_id} no encontrado")

            # Validar cantidad
            if cantidad <= 0:
                raise Exception(
                    f"La cantidad debe ser mayor a 0 para '{producto.nombre}'"
                )

            # Validar precio
            if precio_unitario <= 0:
                raise Exception(
                    f"El precio unitario debe ser mayor a 0 para '{producto.nombre}'"
                )

            subtotal = precio_unitario * cantidad
            total_compra += subtotal

            items_procesados.append(
                {
                    "producto_id": prod_id,
                    "cantidad": cantidad,
                    "precio_unitario": precio_unitario,
                    "subtotal": subtotal,
                }
            )

        # 3. Crear la compra
        fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        nueva_compra = Compra(
            fecha=fecha_actual,
            total=total_compra,
            fk_proveedor=fk_proveedor,
            fk_usuario=fk_usuario,
            observaciones=observaciones,
        )
        nueva_compra.items = items_procesados

        # 4. Guardar en base de datos (esto actualiza el stock automáticamente)
        return CompraRepository.crear_compra(nueva_compra)

    @staticmethod
    def listar_compras():
        """Lista todas las compras"""
        return CompraRepository.listar()

    @staticmethod
    def obtener_compra(id):
        """Obtiene una compra por su ID con todos sus detalles"""
        return CompraRepository.obtener_por_id(id)

    @staticmethod
    def obtener_compras_por_proveedor(proveedor_id):
        """Obtiene todas las compras de un proveedor"""
        return CompraRepository.obtener_compras_por_proveedor(proveedor_id)

    @staticmethod
    def obtener_compras_por_fecha(fecha_inicio, fecha_fin):
        """Obtiene compras en un rango de fechas"""
        return CompraRepository.obtener_compras_por_fecha(fecha_inicio, fecha_fin)
