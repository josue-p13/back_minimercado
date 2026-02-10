from app.services.reporte_service import ReporteService


class ReporteController:
    @staticmethod
    def reporte_ventas_por_fecha(fecha_inicio, fecha_fin):
        """Genera reporte de ventas por rango de fechas"""
        try:
            if not fecha_inicio or not fecha_fin:
                return {
                    "success": False,
                    "message": "Debe proporcionar fecha_inicio y fecha_fin",
                }

            reporte = ReporteService.reporte_ventas_por_fecha(fecha_inicio, fecha_fin)
            return {"success": True, "reporte": reporte}
        except Exception as e:
            return {"success": False, "message": str(e)}

    @staticmethod
    def reporte_productos_mas_vendidos(limite=10):
        """Genera reporte de productos más vendidos"""
        try:
            reporte = ReporteService.reporte_productos_mas_vendidos(limite)
            return {"success": True, "productos": reporte}
        except Exception as e:
            return {"success": False, "message": str(e)}

    @staticmethod
    def reporte_inventario_valorizado():
        """Genera reporte de inventario valorizado"""
        try:
            reporte = ReporteService.reporte_inventario_valorizado()
            return {"success": True, "reporte": reporte}
        except Exception as e:
            return {"success": False, "message": str(e)}

    @staticmethod
    def reporte_cierres_caja(fecha_inicio=None, fecha_fin=None):
        """Genera reporte de cierres de caja"""
        try:
            reporte = ReporteService.reporte_cierres_caja(fecha_inicio, fecha_fin)
            return {"success": True, "cierres": reporte}
        except Exception as e:
            return {"success": False, "message": str(e)}

    @staticmethod
    def reporte_compras_por_fecha(fecha_inicio, fecha_fin):
        """Genera reporte de compras por rango de fechas"""
        try:
            if not fecha_inicio or not fecha_fin:
                return {
                    "success": False,
                    "message": "Debe proporcionar fecha_inicio y fecha_fin",
                }

            reporte = ReporteService.reporte_compras_por_fecha(fecha_inicio, fecha_fin)
            return {"success": True, "reporte": reporte}
        except Exception as e:
            return {"success": False, "message": str(e)}
