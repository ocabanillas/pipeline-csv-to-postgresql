import csv
import psycopg2

try:

    orders_clean = []

    with open("clean_sales.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in(reader):
            if row["status"] == 'completed' and row["price"] != '':
                orders_clean.append(row)
    
    conexion = psycopg2.connect(
        host="172.26.134.55",
        database="streetwear",
        user="postgres",
        password="caban",
        port="5432"
    )
    cursor = conexion.cursor()

    sql_insert = """
    insert into pedidos_limpios (order_id, product, price, status)
    VALUES (%s, %s, %s, %s);
    """

    for order in orders_clean:
        values = (
            int(order['order_id']),
            order['product'],
            float(order['price']),
            order['status']
        )
        cursor.execute(sql_insert, values)
    
    conexion.commit()
    print('pipeline completado, datos inyectados')

    cursor.close()
    conexion.close()
    print('conexiones cerradas')

except Exception as e:
    print(f'pipeline fallido:{e}')