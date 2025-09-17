from flask import Flask, jsonify, request

app = Flask(__name__)


productos = [
    {"id": 1, "nombre": "laptop", "precio": 5500},
    {"id": 2, "nombre": "mouse", "precio": 150},
    {"id": 3, "nombre": "teclado", "precio": 250 },
]

# ejercicios 1
@app.route("/")
def home():
    return "BIENVENIDOS AL SISTEMA DE PRODUCTOS"

@app.route('/acerca')
def acerca():        
    return {'productos': 'Gestion de productos', 'version': '1.0', 'autor': 'NADIA CONDORI SANCHEZ'}

#get - obtener todos los productos
@app.route('/productos', methods=['GET'])  
def obtener_productos():
    return jsonify(productos)

#get - obtener un producto por id
@app.route('/productos/<int:id>', methods=['GET'])
def obtener_producto(id):
    producto=None
    for p in productos:
        if p['id'] == id:
            producto = p
            break
    if producto:
        return jsonify(producto)
    return jsonify({"mensaje": "Producto no encontrado"}), 404

#POST - crear un nuevo producto
@app.route('/productos', methods=['POST'])
def crear_producto():
    nuevo_producto = {
    'id': len(productos) + 1,
    'producto': request.json.get('producto'),
    'precio': request.json.get('precio', False)
    }
    productos.append(nuevo_producto)
    return jsonify({
        'mensaje': 'Producto agregado correctamente',
        'producto': nuevo_producto
    }), 201
        

@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    global productos
    productos = [p for p in productos if p['id'] != id]
    return jsonify({"mensaje": "Producto eliminado"})



if __name__ == "__main__":
    app.run(debug=True)

