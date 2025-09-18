from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        return render_template_string("""
            <h2>¡Hola, {{nombre}}! 👋</h2>
            <a href="/">Volver</a>
        """, nombre=nombre)
    
    return """
        <form method="POST">
            <label>Ingresa tu nombre:</label>
            <input type="text" name="nombre" required>
            <button type="submit">Saludar</button>
        </form>
    """

if __name__ == "__main__":
    app.run(debug=True)
