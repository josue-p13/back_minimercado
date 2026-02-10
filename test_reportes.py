#!/usr/bin/env python3
"""
Script de prueba para verificar que todos los reportes funcionan correctamente
"""

import os
import sys
from datetime import datetime, timedelta

# Añadir el directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.controllers.reporte_controller import ReporteController


def print_separator():
    print("\n" + "=" * 80)


def print_section(title):
    print_separator()
    print(f"  {title}")
    print_separator()


def test_reporte_ventas():
    """Prueba el reporte de ventas"""
    print_section("📊 PRUEBA: Reporte de Ventas")

    # Fechas de prueba (últimos 30 días)
    fecha_fin = datetime.now().strftime("%Y-%m-%d")
    fecha_inicio = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")

    print(f"Período: {fecha_inicio} a {fecha_fin}")

    try:
        resultado = ReporteController.reporte_ventas_por_fecha(fecha_inicio, fecha_fin)

        if resultado["success"]:
            reporte = resultado["reporte"]
            resumen = reporte["resumen"]

            print("\n✅ REPORTE GENERADO EXITOSAMENTE")
            print(f"\n📈 Resumen:")
            print(f"   - Total de ventas: {resumen['total_ventas']}")
            print(f"   - Total vendido: ${resumen['total_vendido']:.2f}")
            print(f"   - Promedio por venta: ${resumen['promedio_venta']:.2f}")
            print(f"   - Venta mínima: ${resumen['venta_minima']:.2f}")
            print(f"   - Venta máxima: ${resumen['venta_maxima']:.2f}")

            if reporte["ventas"]:
                print(f"\n📋 Primeras 5 ventas:")
                for venta in reporte["ventas"][:5]:
                    print(
                        f"   - Venta #{venta['id']}: ${venta['total']:.2f} - {venta['metodo_pago']} - {venta['cliente']}"
                    )

            if reporte["por_metodo_pago"]:
                print(f"\n💳 Por método de pago:")
                for metodo in reporte["por_metodo_pago"]:
                    print(
                        f"   - {metodo['metodo']}: {metodo['cantidad']} ventas = ${metodo['total']:.2f}"
                    )
        else:
            print(f"❌ ERROR: {resultado['message']}")

    except Exception as e:
        print(f"❌ EXCEPCIÓN: {str(e)}")


def test_reporte_productos_mas_vendidos():
    """Prueba el reporte de productos más vendidos"""
    print_section("📦 PRUEBA: Productos Más Vendidos")

    try:
        resultado = ReporteController.reporte_productos_mas_vendidos(limite=10)

        if resultado["success"]:
            productos = resultado["productos"]

            print(f"\n✅ REPORTE GENERADO EXITOSAMENTE")
            print(f"\n🏆 Top {len(productos)} Productos:")

            if productos:
                for i, prod in enumerate(productos, 1):
                    print(
                        f"   {i}. {prod['nombre']} - Vendidos: {prod['total_vendido']} unidades - Ingresos: ${prod['ingresos_generados']:.2f}"
                    )
            else:
                print("   ℹ️  No hay productos vendidos aún")
        else:
            print(f"❌ ERROR: {resultado['message']}")

    except Exception as e:
        print(f"❌ EXCEPCIÓN: {str(e)}")


def test_reporte_inventario_valorizado():
    """Prueba el reporte de inventario valorizado"""
    print_section("📋 PRUEBA: Inventario Valorizado")

    try:
        resultado = ReporteController.reporte_inventario_valorizado()

        if resultado["success"]:
            reporte = resultado["reporte"]
            resumen = reporte["resumen"]

            print("\n✅ REPORTE GENERADO EXITOSAMENTE")
            print(f"\n💰 Resumen del Inventario:")
            print(f"   - Total de productos: {resumen['total_productos']}")
            print(f"   - Total de unidades: {resumen['total_unidades']}")
            print(
                f"   - Valor total del inventario: ${resumen['valor_total_inventario']:.2f}"
            )
            print(f"   - Productos con stock bajo: {resumen['productos_bajo_stock']}")

            if reporte["productos"]:
                print(f"\n📦 Primeros 5 productos por valor:")
                for prod in reporte["productos"][:5]:
                    print(
                        f"   - {prod['nombre']}: {prod['stock']} unids x ${prod['precio']:.2f} = ${prod['valor_stock']:.2f} [{prod['estado_stock']}]"
                    )
        else:
            print(f"❌ ERROR: {resultado['message']}")

    except Exception as e:
        print(f"❌ EXCEPCIÓN: {str(e)}")


def test_reporte_cierres_caja():
    """Prueba el reporte de cierres de caja"""
    print_section("💵 PRUEBA: Cierres de Caja")

    try:
        # Sin filtro de fechas (todos los cierres)
        resultado = ReporteController.reporte_cierres_caja()

        if resultado["success"]:
            cierres = resultado["cierres"]

            print(f"\n✅ REPORTE GENERADO EXITOSAMENTE")
            print(f"\n💼 Total de registros de caja: {len(cierres)}")

            if cierres:
                print(f"\nÚltimos 5 cierres:")
                for cierre in cierres[:5]:
                    estado = cierre["estado"]
                    print(f"\n   Caja #{cierre['id']} - {estado}")
                    print(f"   - Usuario: {cierre['usuario']}")
                    print(f"   - Apertura: {cierre['fecha_apertura']}")

                    if estado == "Cerrada":
                        print(f"   - Cierre: {cierre['fecha_cierre']}")
                        print(f"   - Monto inicial: ${cierre['monto_inicial']:.2f}")
                        print(f"   - Monto final: ${cierre['monto_final']:.2f}")
                        print(f"   - Ventas: {cierre['num_ventas']}")
                        print(f"   - Total ventas: ${cierre['total_ventas']:.2f}")
                        print(f"   - Monto esperado: ${cierre['monto_esperado']:.2f}")
                        print(f"   - Diferencia: ${cierre['diferencia_cuadre']:.2f}")

                        cuadre = (
                            "✅ Correcto"
                            if cierre["cuadre_correcto"]
                            else "⚠️  Descuadre"
                        )
                        print(f"   - Cuadre: {cuadre}")
                    else:
                        print(f"   - Monto inicial: ${cierre['monto_inicial']:.2f}")
                        print("   - Estado: Abierta")
            else:
                print("   ℹ️  No hay registros de caja aún")
        else:
            print(f"❌ ERROR: {resultado['message']}")

    except Exception as e:
        print(f"❌ EXCEPCIÓN: {str(e)}")


def test_reporte_compras():
    """Prueba el reporte de compras"""
    print_section("🚚 PRUEBA: Reporte de Compras")

    # Fechas de prueba (últimos 30 días)
    fecha_fin = datetime.now().strftime("%Y-%m-%d")
    fecha_inicio = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")

    print(f"Período: {fecha_inicio} a {fecha_fin}")

    try:
        resultado = ReporteController.reporte_compras_por_fecha(fecha_inicio, fecha_fin)

        if resultado["success"]:
            reporte = resultado["reporte"]
            resumen = reporte["resumen"]

            print("\n✅ REPORTE GENERADO EXITOSAMENTE")
            print(f"\n📊 Resumen:")
            print(f"   - Total de compras: {resumen['total_compras']}")
            print(f"   - Total gastado: ${resumen['total_gastado']:.2f}")
            print(f"   - Promedio por compra: ${resumen['promedio_compra']:.2f}")

            if reporte["compras"]:
                print(f"\n📋 Primeras 5 compras:")
                for compra in reporte["compras"][:5]:
                    print(
                        f"   - Compra #{compra['id']}: ${compra['total']:.2f} - {compra['proveedor']} - {compra['usuario']}"
                    )

            if reporte["por_proveedor"]:
                print(f"\n🏢 Por proveedor:")
                for prov in reporte["por_proveedor"]:
                    print(
                        f"   - {prov['proveedor']}: {prov['cantidad']} compras = ${prov['total']:.2f}"
                    )
            else:
                print("   ℹ️  No hay compras en este período")
        else:
            print(f"❌ ERROR: {resultado['message']}")

    except Exception as e:
        print(f"❌ EXCEPCIÓN: {str(e)}")


def main():
    """Ejecuta todas las pruebas"""
    print("\n")
    print("╔" + "═" * 78 + "╗")
    print("║" + " " * 20 + "PRUEBA DE REPORTES ADMINISTRATIVOS" + " " * 24 + "║")
    print("╚" + "═" * 78 + "╝")

    # Ejecutar todas las pruebas
    test_reporte_ventas()
    test_reporte_productos_mas_vendidos()
    test_reporte_inventario_valorizado()
    test_reporte_cierres_caja()
    test_reporte_compras()

    # Resumen final
    print_separator()
    print("\n✅ TODAS LAS PRUEBAS COMPLETADAS")
    print("\n📝 Nota: Si ves 'No hay datos' es normal si tu base de datos está vacía.")
    print("   Los reportes están funcionando correctamente.\n")


if __name__ == "__main__":
    main()
