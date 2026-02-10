from app.database.connection import get_connection
from app.models.compra import Compra, DetalleCompra


class CompraRepository:
    @staticmethod
    def crear_compra(compra):
        """Crea una nueva compra con sus detalles"""
        conn = get_connection()
        cursor = conn.cursor()
        try:
            # Insertar cabecera de compra
            cursor.execute(
                """
                INSERT INTO compra (fecha, total, fk_proveedor, fk_usuario, observaciones)
                VALUES (?, ?, ?, ?, ?)
            """,
                (
                    compra.fecha,
                    compra.total,
                    compra.fk_proveedor,
                    compra.fk_usuario,
                    compra.observaciones,
                ),
            )

            compra_id = cursor.lastrowid
            compra.id = compra_id

            # Insertar detalles de compra y actualizar stock
            for item in compra.items:
                # Insertar detalle
                cursor.execute(
                    """
                    INSERT INTO detalle_compra (fk_compra, fk_producto, cantidad, precio_unitario, subtotal)
                    VALUES (?, ?, ?, ?, ?)
                """,
                    (
                        compra_id,
                        item["producto_id"],
                        item["cantidad"],
                        item["precio_unitario"],
                        item["subtotal"],
                    ),
                )

                # Actualizar stock del producto
                cursor.execute(
                    """
                    UPDATE producto
                    SET stock = stock + ?
                    WHERE id = ?
                """,
                    (item["cantidad"], item["producto_id"]),
                )

            conn.commit()
            return compra
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    @staticmethod
    def listar():
        """Lista todas las compras con información del proveedor"""
        conn = get_connection()
        cursor = conn.cursor()

        query = """
            SELECT c.id, c.fecha, c.total, p.nombre as proveedor, u.username as usuario, c.observaciones
            FROM compra c
            LEFT JOIN proveedor p ON c.fk_proveedor = p.id
            LEFT JOIN usuario u ON c.fk_usuario = u.id
            ORDER BY c.id DESC
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        conn.close()

        return [
            {
                "id": r[0],
                "fecha": r[1],
                "total": r[2],
                "proveedor": r[3],
                "usuario": r[4],
                "observaciones": r[5],
            }
            for r in rows
        ]

    @staticmethod
    def obtener_por_id(id):
        """Obtiene una compra por su ID con todos sus detalles"""
        conn = get_connection()
        cursor = conn.cursor()

        # Obtener cabecera
        cursor.execute(
            """
            SELECT c.*, p.nombre as proveedor_nombre
            FROM compra c
            LEFT JOIN proveedor p ON c.fk_proveedor = p.id
            WHERE c.id = ?
        """,
            (id,),
        )
        row = cursor.fetchone()

        if not row:
            conn.close()
            return None

        compra_dict = {
            "id": row[0],
            "fecha": row[1],
            "total": row[2],
            "fk_proveedor": row[3],
            "fk_usuario": row[4],
            "observaciones": row[5],
            "proveedor_nombre": row[6],
            "items": [],
        }

        # Obtener detalles
        cursor.execute(
            """
            SELECT d.cantidad, d.precio_unitario, d.subtotal, p.nombre, p.id
            FROM detalle_compra d
            JOIN producto p ON d.fk_producto = p.id
            WHERE d.fk_compra = ?
        """,
            (id,),
        )

        detalles = cursor.fetchall()
        conn.close()

        for d in detalles:
            compra_dict["items"].append(
                {
                    "cantidad": d[0],
                    "precio_unitario": d[1],
                    "subtotal": d[2],
                    "producto": d[3],
                    "producto_id": d[4],
                }
            )

        return compra_dict

    @staticmethod
    def obtener_compras_por_proveedor(proveedor_id):
        """Obtiene todas las compras de un proveedor específico"""
        conn = get_connection()
        cursor = conn.cursor()

        query = """
            SELECT c.id, c.fecha, c.total, c.observaciones
            FROM compra c
            WHERE c.fk_proveedor = ?
            ORDER BY c.fecha DESC
        """
        cursor.execute(query, (proveedor_id,))
        rows = cursor.fetchall()
        conn.close()

        return [
            {"id": r[0], "fecha": r[1], "total": r[2], "observaciones": r[3]}
            for r in rows
        ]

    @staticmethod
    def obtener_compras_por_fecha(fecha_inicio, fecha_fin):
        """Obtiene compras en un rango de fechas"""
        conn = get_connection()
        cursor = conn.cursor()

        query = """
            SELECT c.id, c.fecha, c.total, p.nombre as proveedor
            FROM compra c
            LEFT JOIN proveedor p ON c.fk_proveedor = p.id
            WHERE c.fecha BETWEEN ? AND ?
            ORDER BY c.fecha DESC
        """
        cursor.execute(query, (fecha_inicio, fecha_fin))
        rows = cursor.fetchall()
        conn.close()

        return [
            {"id": r[0], "fecha": r[1], "total": r[2], "proveedor": r[3]} for r in rows
        ]
