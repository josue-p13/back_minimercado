"""
Conexión a base de datos SQLite
"""

import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "minimercado.db")


def get_connection():
    """Obtiene una conexión a la base de datos"""
    return sqlite3.connect(DB_PATH)


def init_db():
    """Inicializa las tablas de la base de datos"""
    conn = get_connection()
    cursor = conn.cursor()

    # Tabla Usuario (RNF2 - Roles: Admin, Cajero, Auxiliar)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuario (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            rol TEXT NOT NULL CHECK(rol IN ('Admin', 'Cajero', 'Auxiliar')),
            activo INTEGER DEFAULT 1
        )
    """)

    # Tabla Proveedor
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS proveedor (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            telefono TEXT,
            direccion TEXT,
            activo INTEGER DEFAULT 1
        )
    """)

    # Tabla Producto (RF10 - Control de inventario)
    # ACTUALIZADO: Se agrega columna 'codigo_barras'
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS producto (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL,
            stock INTEGER DEFAULT 0,
            stock_minimo INTEGER DEFAULT 5,
            fk_proveedor INTEGER,
            codigo_barras TEXT,
            activo INTEGER DEFAULT 1,
            FOREIGN KEY (fk_proveedor) REFERENCES proveedor(id)
        )
    """)

    # Tabla Cliente
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cliente (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            telefono TEXT,
            email TEXT,
            activo INTEGER DEFAULT 1
        )
    """)

    # Tabla Caja (RF20, RF21 - Control de apertura/cierre)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS caja (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha_apertura TEXT NOT NULL,
            fecha_cierre TEXT,
            monto_inicial REAL NOT NULL,
            monto_final REAL,
            fk_usuario INTEGER,
            estado TEXT DEFAULT 'Abierta' CHECK(estado IN ('Abierta', 'Cerrada')),
            FOREIGN KEY (fk_usuario) REFERENCES usuario(id)
        )
    """)

    # Tabla Venta (RF14, RF15 - Procesar ventas)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS venta (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT NOT NULL,
            total REAL NOT NULL,
            fk_cliente INTEGER,
            fk_usuario INTEGER,
            fk_caja INTEGER,
            metodo_pago TEXT,
            monto_pago REAL,
            cambio REAL,
            referencia TEXT,
            FOREIGN KEY (fk_cliente) REFERENCES cliente(id),
            FOREIGN KEY (fk_usuario) REFERENCES usuario(id),
            FOREIGN KEY (fk_caja) REFERENCES caja(id)
        )
    """)

    # Tabla DetalleVenta (RF14, RF15 - Detalle de productos en venta)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detalle_venta (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fk_venta INTEGER,
            fk_producto INTEGER,
            cantidad INTEGER NOT NULL,
            precio_unitario REAL NOT NULL,
            subtotal REAL NOT NULL,
            FOREIGN KEY (fk_venta) REFERENCES venta(id),
            FOREIGN KEY (fk_producto) REFERENCES producto(id)
        )
    """)

    # Tabla Compra (Registro de compras a proveedores)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS compra (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT NOT NULL,
            total REAL NOT NULL,
            fk_proveedor INTEGER NOT NULL,
            fk_usuario INTEGER,
            observaciones TEXT,
            FOREIGN KEY (fk_proveedor) REFERENCES proveedor(id),
            FOREIGN KEY (fk_usuario) REFERENCES usuario(id)
        )
    """)

    # Tabla DetalleCompra (Detalle de productos en cada compra)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detalle_compra (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fk_compra INTEGER,
            fk_producto INTEGER,
            cantidad INTEGER NOT NULL,
            precio_unitario REAL NOT NULL,
            subtotal REAL NOT NULL,
            FOREIGN KEY (fk_compra) REFERENCES compra(id),
            FOREIGN KEY (fk_producto) REFERENCES producto(id)
        )
    """)

    conn.commit()
    conn.close()
    print("Base de datos inicializada correctamente")


def crear_usuarios_prueba():
    """Crea usuarios de prueba si no existen"""
    from passlib.context import CryptContext

    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

    conn = get_connection()
    cursor = conn.cursor()

    usuarios_prueba = [
        {
            "nombre": "Administrador",
            "username": "admin",
            "password": "admin123",
            "rol": "Admin",
        },
        {
            "nombre": "Juan Cajero",
            "username": "cajero",
            "password": "cajero123",
            "rol": "Cajero",
        },
        {
            "nombre": "María Auxiliar",
            "username": "auxiliar",
            "password": "auxiliar123",
            "rol": "Auxiliar",
        },
    ]

    for usuario in usuarios_prueba:
        # Verificar si el usuario ya existe
        cursor.execute(
            "SELECT id FROM usuario WHERE username = ?", (usuario["username"],)
        )
        if cursor.fetchone() is None:
            password_hash = pwd_context.hash(usuario["password"])
            cursor.execute(
                """
                INSERT INTO usuario (nombre, username, password_hash, rol, activo)
                VALUES (?, ?, ?, ?, 1)
            """,
                (usuario["nombre"], usuario["username"], password_hash, usuario["rol"]),
            )
            print(
                f"✅ Usuario creado: {usuario['username']} (password: {usuario['password']})"
            )
        else:
            print(f"ℹ️  Usuario ya existe: {usuario['username']}")

    conn.commit()
    conn.close()
    print("\n=== USUARIOS DE PRUEBA ===")
    print("Admin:    username='admin'    password='admin123'")
    print("Cajero:   username='cajero'   password='cajero123'")
    print("Auxiliar: username='auxiliar' password='auxiliar123'")
    print("==========================\n")
