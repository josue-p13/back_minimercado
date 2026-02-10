from app.services.compra_service import CompraService


class CompraController:
    @staticmethod
    def realizar_compra(compra_request):
        """Procesa una nueva compra a proveedor"""
        try:
            usuario_id = compra_request.fk_usuario if compra_request.fk_usuario else 1

            compra = CompraService.realizar_compra(
                compra_request.items,
                compra_request.fk_proveedor,
                usuario_id,
                compra_request.observaciones,
            )

            return {
                "success": True,
                "message": "Compra registrada correctamente",
                "compra_id": compra.id,
                "total": compra.total,
            }
        except Exception as e:
            return {"success": False, "message": str(e)}

    @staticmethod
    def listar_compras():
        """Lista todas las compras"""
        try:
            compras = CompraService.listar_compras()
            return {"success": True, "compras": compras}
        except Exception as e:
            return {"success": False, "message": str(e)}

    @staticmethod
    def obtener_compra(id):
        """Obtiene una compra por ID"""
        try:
            compra = CompraService.obtener_compra(id)
            if compra:
                return {"success": True, "compra": compra}
            else:
                return {"success": False, "message": "Compra no encontrada"}
        except Exception as e:
            return {"success": False, "message": str(e)}

    @staticmethod
    def obtener_compras_por_proveedor(proveedor_id):
        """Obtiene compras de un proveedor específico"""
        try:
            compras = CompraService.obtener_compras_por_proveedor(proveedor_id)
            return {"success": True, "compras": compras}
        except Exception as e:
            return {"success": False, "message": str(e)}

    @staticmethod
    def obtener_compras_por_fecha(fecha_inicio, fecha_fin):
        """Obtiene compras en un rango de fechas"""
        try:
            compras = CompraService.obtener_compras_por_fecha(fecha_inicio, fecha_fin)
            return {"success": True, "compras": compras}
        except Exception as e:
            return {"success": False, "message": str(e)}
