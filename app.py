from flask import Flask,jsonify,render_template
from flask_mysqldb import MySQL
app=Flask(__name__)
mysql = MySQL(app)

# conexion a la BD tienda_db en mysql

app.config['MYSQL_HOST'] = "localhost"
app.config['MYSQL_USER'] = "root"
app.config['MYSQL_PASSWORD'] = ""
app.config['MYSQL_DB'] = "tienda_db"



@app.route('/')
def inicio():
    return "Servidor flask en ejecucion"

#ENDPOINTS
#PRODUCTO MAS CARO
@app.route('/productos/mas-caro', methods=['GET'])
def producto_mas_caro():
    cursor = mysql.connection.cursor()
    sql = "select * from producto " \
          "where precio=(SELECT max(precio) FROM producto)"
    cursor.execute(sql)
    datos = cursor.fetchall()
    productos=[]
    for fila in datos:
        productos.append(
            {
                "id": fila[0],
                "nombre": fila[1],
                "precio": float(fila[2]),
                "stock": fila[3],
                "categoria_id": fila[4]
            }
        )
    cursor.close()
    return jsonify(productos) 

#PRODUCTO CON POCO STOCK
@app.route('/productos/poco-stock', methods=['GET'])
def producto_poco_stock():
    cursor=mysql.connection.cursor()
    sql = "select * from producto " \
          "where stock=(SELECT min(stock) FROM producto)"
    cursor.execute(sql)
    datos = cursor.fetchall()
    productos=[]
    for fila in datos:
        productos.append(
            {
                "id": fila[0],
                "nombre": fila[1],
                "precio": float(fila[2]),
                "stock": fila[3],
                "categoria_id": fila[4]
            }
        )
    cursor.close()
    return jsonify(productos)

#CANTIDAD DE PRODUCTOS POR CATEGORIA
@app.route('/categorias/contar-productos', methods=['GET'])
def contar_por_categoria():
    cursor=mysql.connection.cursor()
    sql= "SELECT c.nombre, count(p.id) from categoria c " \
         "left join producto p on p.categoria_id=c.id " \
         "GROUP BY c.nombre"
    cursor.execute(sql)
    datos=cursor.fetchall()
    categorias=[]
    for fila in datos:
        categorias.append(
            {
                "categoria": fila[0],
                "cantidad_productos": fila[1]
            }
        )
    cursor.close()
    return jsonify(categorias)

if __name__ =='__main__':
    app.run(debug=True)
