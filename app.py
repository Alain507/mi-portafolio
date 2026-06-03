from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/proyectos')
def proyectos():
    proyectos_lista = [
        {"nombre": "Bot de Telegram", "desc": "Bot con Python y API de IA", "tech": "Python, Telegram API"},
        {"nombre": "Plan ISO 27001", "desc": "Protocolo de ciberseguridad institucional", "tech": "COBIT, ISO 27001"},
        {"nombre": "Kaizen Lab", "desc": "Contenido educativo de ciberseguridad", "tech": "Instagram, Canva"},
    ]
    return render_template('proyectos.html', proyectos=proyectos_lista)

if __name__ == '__main__':
    app.run(debug=True)