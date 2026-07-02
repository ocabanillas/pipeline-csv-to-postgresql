import psycopg2

try:
    # Intenta conectar con tus credenciales locales
    conexion = psycopg2.connect(
        host="172.26.134.55",
        database="streetwear",  # <-- Pon el nombre de tu BD de Postgres
        user="postgres",
        password="caban",     # <-- Pon tu contraseña de Postgres
        port="5432"
    )
    
    
    # 2. Creamos el cursor (nuestro brazo ejecutor en la BD)
    cursor = conexion.cursor()
    
    # 3. Escribimos la orden SQL en una variable de texto
    sql_crear_tabla = """
    CREATE TABLE IF NOT EXISTS pedidos_limpios (
        id SERIAL PRIMARY KEY,
        order_id INT NOT NULL,
        product VARCHAR(100) NOT NULL,
        price NUMERIC(10, 2) NOT NULL,
        status VARCHAR(50) NOT NULL
    );
    """
    
    # 4. Le decimos al cursor que ejecute el SQL
    cursor.execute(sql_crear_tabla)
    
    # 5. CRUCIAL EN SQL: Confirmar los cambios (Hacer un COMMIT)
    # Si no haces commit, los cambios se quedan en el aire y Postgres los borra al cerrar
    conexion.commit()
    print("🏗️ ¡Tabla 'pedidos_limpios' creada con éxito en PostgreSQL!")
    
    # 6. Cerramos tanto el cursor como la conexión
    cursor.close()
    conexion.close()
    print("🚪 Conexiones cerradas.")

except Exception as e:
    print(f"❌ Error al crear la tabla: {e}")