# Importa la clase Flask desde la librería flask
from flask import Flask

# Crea una instancia de la aplicación Flask
app = Flask(__name__)

# Define una ruta (URL) para la página principal "/"
@app.route('/')
def hola_mundo():
    # Mensaje específico para la rama 1
    return 'Hola 👋 Esta es mi rama1 y sí me salió bien.'

# Segunda ruta "/estado"
@app.route('/estado')
def estado():
    return 'Rama1 funcionando correctamente ✔️'

# Verifica si este archivo es el programa principal que se está ejecutando
if __name__ == '__main__':
    # Inicia el servidor web
    app.run(host='0.0.0.0', port=5000)
