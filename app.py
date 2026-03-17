# Importar Flask desde el paquete flask 
from flask import Flask
# Importar la función render_template para buscar y mostrar el archivo html
from flask import render_template
from flask import request

# Creación de la aplicación Flask 
app = Flask(__name__)

@app.route("/", methods =["GET", "POST"])

def inicio():
    if request.method == "POST":
    
        nombre = request.form["nombre"]
        nota1 = int(request.form["nota1"])
        nota2 = int(request.form["nota2"])
        nota3 = int(request.form["nota3"])
        
        promedio = (nota1 + nota2 + nota3) / 3
        #Envio los datos al archivo resultado.html
        return render_template("resultado.html", nombre = nombre, promedio = promedio )
    return render_template("index.html")
app.run(debug=True)