#!/usr/bin/env python3
"""
Script de prueba para verificar la autenticación
"""

import os
import sys

# Añadir el directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.auth_service import AuthService


def test_login():
    """Probar el login con los usuarios de prueba"""

    usuarios_prueba = [
        {"username": "admin", "password": "admin123"},
        {"username": "cajero", "password": "cajero123"},
        {"username": "auxiliar", "password": "auxiliar123"},
    ]

    print("\n" + "=" * 50)
    print("PROBANDO LOGIN CON USUARIOS DE PRUEBA")
    print("=" * 50 + "\n")

    for usuario in usuarios_prueba:
        print(f"Probando login para: {usuario['username']}")
        resultado = AuthService.login(usuario["username"], usuario["password"])

        if resultado["success"]:
            print(f"✅ LOGIN EXITOSO")
            print(f"   - Usuario: {resultado['usuario']['nombre']}")
            print(f"   - Rol: {resultado['usuario']['rol']}")
            print(f"   - Token generado: {resultado['token'][:50]}...")
        else:
            print(f"❌ LOGIN FALLIDO: {resultado['message']}")

        print()

    # Probar con credenciales incorrectas
    print("Probando con contraseña incorrecta...")
    resultado = AuthService.login("admin", "password_incorrecta")
    if not resultado["success"]:
        print(f"✅ Correctamente rechazado: {resultado['message']}")
    else:
        print(f"❌ ERROR: No debería haber permitido el login")

    print("\n" + "=" * 50)
    print("PRUEBAS COMPLETADAS")
    print("=" * 50 + "\n")


if __name__ == "__main__":
    test_login()
