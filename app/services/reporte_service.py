from datetime import datetime

from app.database.connection import get_connection


class ReporteService:
    @staticmethod
    def reporte_ventas_por_fecha(fecha_inicio, fecha_fin):
        """
        Genera reporte de ventas en un rango de fechas
        Incluye: total vendido, cantidad de ventas, promedio
        """
        conn = get_connection()
        cursor = conn.cursor()

        try:
            # Obtener resumen general
            cursor.execute(
                """
                SELECT
                    COUNT(*) as total_ventas,
                    SUM(total) as total_vendido,
                    AVG(total) as promedio_venta,
                    MIN(total) as venta_minima,
                    MAX(total) as venta_maxima
                FROM venta
                WHERE fecha BETWEEN ? AND ?
            """,
                (fecha_inicio, fecha_fin),
            )
            resumen = cursor.fetchone()

            # Obtener detalle de ventas
            cursor.execute(
                """
                SELECT
                    v.id,
                    v.fecha,
                    v.total,
                    v.metodo_pago,
                    COALESCE(c.nombre, 'Consumidor Final') as cliente,
                    u.username as vendedor
                FROM venta v
                LEFT JOIN cliente c ON v.fk_cliente = c.id
                LEFT JOIN usuario u ON v.fk_usuario = u.id
                WHERE v.fecha BETWEEN ? AND ?
                ORDER BY v.fecha DESC
            """,
                (fecha_inicio, fecha_fin),
            )
            ventas = cursor.fetchall()

            # Ventas por método de pago
            cursor.execute(
                """
                SELECT
                    metodo_pago,
                    COUNT(*) as cantidad,
                    SUM(total) as total
                FROM venta
                WHERE fecha BETWEEN ? AND ?
                GROUP BY metodo_pago
            """,
                (fecha_inicio, fecha_fin),
            )
            por_metodo_pago = cursor.fetchall()

            conn.close()

            return {
                "resumen": {
                    "total_ventas": resumen[0] or 0,
                    "total_vendido": round(resumen[1], 2) if resumen[1] else 0,
                    "promedio_venta": round(resumen[2], 2) if resumen[2] else 0,
                    "venta_minima": round(resumen[3], 2) if resumen[3] else 0,
                    "venta_maxima": round(resumen[4], 2) if resumen[4] else 0,
                },
                "ventas": [
                    {
                        "id": v[0],
                        "fecha": v[1],
                        "total": v[2],
                        "metodo_pago": v[3],
                        "cliente": v[4],
                        "vendedor": v[5],
                    }
                    for v in ventas
                ],
                "por_metodo_pago": [
                    {"metodo": m[0], "cantidad": m[1], "total": round(m[2], 2)}
                    for m in por_metodo_pago
                ],
                "fecha_inicio": fecha_inicio,
                "fecha_fin": fecha_fin,
            }

        except Exception as e:
            conn.close()
            raise e

    @staticmethod
    def reporte_productos_mas_vendidos(limite=10):
        """
        Genera reporte de productos más vendidos
        """
        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute(
                """
                SELECT
                    p.id,
                    p.nombre,
                    p.precio,
                    p.stock,
                    SUM(dv.cantidad) as total_vendido,
                    SUM(dv.subtotal) as ingresos_generados,
                    COUNT(DISTINCT dv.fk_venta) as num_ventas
                FROM detalle_venta dv
                JOIN producto p ON dv.fk_producto = p.id
                GROUP BY p.id, p.nombre, p.precio, p.stock
                ORDER BY total_vendido DESC
                LIMIT ?
            """,
                (limite,),
            )

            productos = cursor.fetchall()
            conn.close()

            return [
                {
                    "id": p[0],
                    "nombre": p[1],
                    "precio": p[2],
                    "stock_actual": p[3],
                    "total_vendido": p[4],
                    "ingresos_generados": round(p[5], 2),
                    "num_ventas": p[6],
                }
                for p in productos
            ]

        except Exception as e:
            conn.close()
            raise e

    @staticmethod
    def reporte_inventario_valorizado():
        """
        Genera reporte del inventario con su valor total
        """
        conn = get_connection()
        cursor = conn.cursor()

        try:
            # Obtener productos con valorización
            cursor.execute(
                """
                SELECT
                    p.id,
                    p.nombre,
                    p.precio,
                    p.stock,
                    p.stock_minimo,
                    (p.precio * p.stock) as valor_stock,
                    COALESCE(pr.nombre, 'Sin proveedor') as proveedor,
                    CASE
                        WHEN p.stock <= p.stock_minimo THEN 'Bajo'
                        WHEN p.stock <= (p.stock_minimo * 2) THEN 'Medio'
                        ELSE 'Suficiente'
                    END as estado_stock
                FROM producto p
                LEFT JOIN proveedor pr ON p.fk_proveedor = pr.id
                WHERE p.activo = 1
                ORDER BY valor_stock DESC
            """
            )

            productos = cursor.fetchall()

            # Calcular totales
            cursor.execute(
                """
                SELECT
                    COUNT(*) as total_productos,
                    SUM(stock) as total_unidades,
                    SUM(precio * stock) as valor_total_inventario
                FROM producto
                WHERE activo = 1
            """
            )

            totales = cursor.fetchone()

            # Productos con stock bajo
            cursor.execute(
                """
                SELECT COUNT(*)
                FROM producto
                WHERE activo = 1 AND stock <= stock_minimo
            """
            )

            productos_bajo_stock = cursor.fetchone()[0]

            conn.close()

            return {
                "resumen": {
                    "total_productos": totales[0] or 0,
                    "total_unidades": totales[1] or 0,
                    "valor_total_inventario": round(totales[2], 2) if totales[2] else 0,
                    "productos_bajo_stock": productos_bajo_stock,
                },
                "productos": [
                    {
                        "id": p[0],
                        "nombre": p[1],
                        "precio": p[2],
                        "stock": p[3],
                        "stock_minimo": p[4],
                        "valor_stock": round(p[5], 2),
                        "proveedor": p[6],
                        "estado_stock": p[7],
                    }
                    for p in productos
                ],
            }

        except Exception as e:
            conn.close()
            raise e

    @staticmethod
    def reporte_cierres_caja(fecha_inicio=None, fecha_fin=None):
        """
        Genera reporte de cierres de caja con cuadre
        """
        conn = get_connection()
        cursor = conn.cursor()

        try:
            query = """
                SELECT
                    c.id,
                    c.fecha_apertura,
                    c.fecha_cierre,
                    c.monto_inicial,
                    c.monto_final,
                    c.estado,
                    u.username as usuario,
                    (c.monto_final - c.monto_inicial) as diferencia
                FROM caja c
                LEFT JOIN usuario u ON c.fk_usuario = u.id
            """

            if fecha_inicio and fecha_fin:
                query += " WHERE c.fecha_apertura BETWEEN ? AND ?"
                cursor.execute(query + " ORDER BY c.id DESC", (fecha_inicio, fecha_fin))
            else:
                cursor.execute(query + " ORDER BY c.id DESC")

            cajas = cursor.fetchall()

            # Calcular ventas por cada caja cerrada
            resultado = []
            for caja in cajas:
                caja_id = caja[0]

                # Solo calcular ventas si la caja está cerrada
                if caja[5] == "Cerrada":
                    cursor.execute(
                        """
                        SELECT
                            COUNT(*) as num_ventas,
                            COALESCE(SUM(total), 0) as total_ventas
                        FROM venta
                        WHERE fk_caja = ?
                    """,
                        (caja_id,),
                    )
                    ventas_info = cursor.fetchone()

                    # Cuadre: monto_final - monto_inicial debe ser igual al total de ventas
                    monto_esperado = caja[3] + ventas_info[1]  # inicial + ventas
                    diferencia_cuadre = caja[4] - monto_esperado if caja[4] else 0

                    resultado.append(
                        {
                            "id": caja[0],
                            "fecha_apertura": caja[1],
                            "fecha_cierre": caja[2],
                            "monto_inicial": caja[3],
                            "monto_final": caja[4],
                            "estado": caja[5],
                            "usuario": caja[6],
                            "num_ventas": ventas_info[0],
                            "total_ventas": round(ventas_info[1], 2),
                            "monto_esperado": round(monto_esperado, 2),
                            "diferencia_cuadre": round(diferencia_cuadre, 2),
                            "cuadre_correcto": abs(diferencia_cuadre) < 0.01,
                        }
                    )
                else:
                    # Caja abierta
                    resultado.append(
                        {
                            "id": caja[0],
                            "fecha_apertura": caja[1],
                            "fecha_cierre": caja[2],
                            "monto_inicial": caja[3],
                            "monto_final": caja[4],
                            "estado": caja[5],
                            "usuario": caja[6],
                            "num_ventas": 0,
                            "total_ventas": 0,
                            "monto_esperado": 0,
                            "diferencia_cuadre": 0,
                            "cuadre_correcto": None,
                        }
                    )

            conn.close()
            return resultado

        except Exception as e:
            conn.close()
            raise e

    @staticmethod
    def reporte_compras_por_fecha(fecha_inicio, fecha_fin):
        """
        Genera reporte de compras a proveedores en un rango de fechas
        """
        conn = get_connection()
        cursor = conn.cursor()

        try:
            # Obtener resumen general
            cursor.execute(
                """
                SELECT
                    COUNT(*) as total_compras,
                    SUM(total) as total_gastado,
                    AVG(total) as promedio_compra
                FROM compra
                WHERE fecha BETWEEN ? AND ?
            """,
                (fecha_inicio, fecha_fin),
            )
            resumen = cursor.fetchone()

            # Obtener detalle de compras
            cursor.execute(
                """
                SELECT
                    c.id,
                    c.fecha,
                    c.total,
                    p.nombre as proveedor,
                    u.username as usuario,
                    c.observaciones
                FROM compra c
                LEFT JOIN proveedor p ON c.fk_proveedor = p.id
                LEFT JOIN usuario u ON c.fk_usuario = u.id
                WHERE c.fecha BETWEEN ? AND ?
                ORDER BY c.fecha DESC
            """,
                (fecha_inicio, fecha_fin),
            )
            compras = cursor.fetchall()

            # Compras por proveedor
            cursor.execute(
                """
                SELECT
                    p.nombre,
                    COUNT(*) as cantidad,
                    SUM(c.total) as total
                FROM compra c
                LEFT JOIN proveedor p ON c.fk_proveedor = p.id
                WHERE c.fecha BETWEEN ? AND ?
                GROUP BY p.nombre
                ORDER BY total DESC
            """,
                (fecha_inicio, fecha_fin),
            )
            por_proveedor = cursor.fetchall()

            conn.close()

            return {
                "resumen": {
                    "total_compras": resumen[0] or 0,
                    "total_gastado": round(resumen[1], 2) if resumen[1] else 0,
                    "promedio_compra": round(resumen[2], 2) if resumen[2] else 0,
                },
                "compras": [
                    {
                        "id": c[0],
                        "fecha": c[1],
                        "total": c[2],
                        "proveedor": c[3],
                        "usuario": c[4],
                        "observaciones": c[5],
                    }
                    for c in compras
                ],
                "por_proveedor": [
                    {"proveedor": p[0], "cantidad": p[1], "total": round(p[2], 2)}
                    for p in por_proveedor
                ],
                "fecha_inicio": fecha_inicio,
                "fecha_fin": fecha_fin,
            }

        except Exception as e:
            conn.close()
            raise e
