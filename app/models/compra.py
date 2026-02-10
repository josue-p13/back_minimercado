"""
Modelo Compra
Representa una compra realizada a un proveedor
"""


class Compra:
    def __init__(
        self,
        id=None,
        fecha=None,
        total=None,
        fk_proveedor=None,
        fk_usuario=None,
        observaciones=None,
        items=None,
    ):
        self.id = id
        self.fecha = fecha
        self.total = total
        self.fk_proveedor = fk_proveedor
        self.fk_usuario = fk_usuario
        self.observaciones = observaciones
        self.items = items if items else []

    def to_dict(self):
        return {
            "id": self.id,
            "fecha": self.fecha,
            "total": self.total,
            "fk_proveedor": self.fk_proveedor,
            "fk_usuario": self.fk_usuario,
            "observaciones": self.observaciones,
            "items": self.items,
        }


class DetalleCompra:
    def __init__(
        self,
        id=None,
        fk_compra=None,
        fk_producto=None,
        cantidad=None,
        precio_unitario=None,
        subtotal=None,
        nombre_producto=None,
    ):
        self.id = id
        self.fk_compra = fk_compra
        self.fk_producto = fk_producto
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario
        self.subtotal = subtotal
        self.nombre_producto = nombre_producto

    def to_dict(self):
        return {
            "id": self.id,
            "fk_compra": self.fk_compra,
            "fk_producto": self.fk_producto,
            "cantidad": self.cantidad,
            "precio_unitario": self.precio_unitario,
            "subtotal": self.subtotal,
            "nombre_producto": self.nombre_producto,
        }
