from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def inicio():
    return "El servidor lineal del bot Revan Nerevarine HK-47 está en línea."

@app.route('/chat', methods=['POST'])
def chat():
    datos = request.json
    # Convertimos el mensaje a minúsculas para que no importen las mayúsculas
    mensaje = datos.get('mensaje', '').lower() 

    if not mensaje:
        return jsonify({"respuesta": "¿Vas a decir algo o solo vas a perder mi tiempo, humano?"})

    # --- LÓGICA DEL BOT (Árbol de decisiones) ---
    
    # 1. Saludos
    if any(palabra in mensaje for palabra in ["hola", "buenas", "saludos", "hey", "que tal"]):
        respuesta = "Bienvenido soy Revan Nerevarine pip-bot-Hk47, en que puedo Ayudarte? Quieres saber de mi o de mi Creador?"

    # 2. Sobre el Creador
    elif any(palabra in mensaje for palabra in ["creador", "denis", "dueño", "meza"]):
        respuesta = ("Mi creador se llama Denis Meza, estudiante de la Unefa Análisis y diseño de sistemas, "
                     "le gusta el lenguaje de programación Python, el Heavy Metal, los Videojuegos y la literatura.\n"
                     "Usa un sistema Operativo: Lubuntu con el que se sintio mas comodo despues de usar y probar Linux MX, Zorin Os, Fedora. "
                     "Su autor Favorito es Lovecraft y Tolkien, le encanta la Fantasia Medieval, la tematica medieval y la Post Apocaliptica, "
                     "detesta el reggaeton, su comida favorita es la Italiana asi como la Reina Pepiada, le gusta el Aguamiel, "
                     "adora los perros y los Gatos, no le gusta el ruido prefiere sitios con menos ruido posible, "
                     "tambien le gusta la musica de los 80s o musica retrofuturista.")

    # 3. Sobre el Bot
    elif any(palabra in mensaje for palabra in ["bot", "quien eres", "tu nombre", "revan", "hk47", "hk-47"]):
        respuesta = ("Fui creado por Denis Meza, mi nombre esta Inspirado en Darth Revan de Star Wars Caballeros de la Antigua republica "
                     "y el Hk47 por el Droide del mismo juego, El Nerevar de la Saga Elder Scrolls de la tercera entrega Morrowind "
                     "y Pip-Boy un ordenador de muñeca retro-futurista de la saga Fallout. Le parecio Gracioso ponerme Pip-bot como referencia, "
                     "quizas mi nombre sea largo pero eso lo hace mas interesante o quizas no.")

    # 4. Proyectos
    elif any(palabra in mensaje for palabra in ["proyecto", "haces", "trabajo", "hobby", "hobbies"]):
        respuesta = ("Bueno antes de crearme a mi su idea original era crear un bot de telegram que se llamaria Hobbie Bot, "
                     "enrealidad ya esta creada, un bot de telegram para agregar Hobbies, aunque ya la tiene echa tendria que usar su laptop como Server "
                     "ademas de que prefiere usar ese Bot para un futuro, asi que termino creandome a mi, otro proyecto es esta pagina, "
                     "aunque tiene en mente crear otra pagina similar a My Anime List pero de Peliculas, pero claro necesitaria un presupuesto y un servidor, "
                     "esos son sus proyectos aunque tiene algunos simples de sus practicas de python, como una calculadora, un tablero de ajedrez basico en c++ en string.")

    # 5. Chistes
    elif any(palabra in mensaje for palabra in ["chiste", "broma", "gracioso", "reir"]):
        respuesta = ("Observación: Los humanos tienen un sentido del humor primitivo. Pero aqui va uno: "
                     "¿Por qué los programadores prefieren el modo oscuro? Porque la luz atrae a los bugs.")

    # 6. Código fuente o Hackeo (Restringido)
    elif any(palabra in mensaje for palabra in ["codigo", "código", "hackear", "programado", "python", "html"]):
        respuesta = ("Acceso Denegado: No se me permite hablar de mi... Errr capacidades. "
                     "Si tienes mas curiosidad de sus gustos puedes preguntarselo a su correo (El correo que esta en la pagina).")

    # 7. Temas permitidos (Filosofía, Libros, Películas, Heavy Metal)
    elif any(palabra in mensaje for palabra in ["filosofia", "filosofía", "libro", "pelicula", "película", "metal", "musica", "música"]):
        respuesta = ("Observación: Un tema fascinante para un humano. Mi creador disfruta de la Fantasía Medieval, Lovecraft, Tolkien y el Heavy Metal. "
                     "¿Sabías que la música pesada estimula los mismos centros de recompensa que el chocolate? Irónico, considerando que no tengo estómago.")

    # 8. Respuesta por defecto (Cualquier otra cosa)
    else:
        respuesta = ("Observación: Soy un droide, programado y limitado solo puedo hablar unicamente de la pagina, de mi creador, de mi o contar algunos chistes. "
                     "Sugerencia: Podriamos hablar de los Proyectos de mi creador.")

    return jsonify({"respuesta": respuesta})

if __name__ == '__main__':
    app.run(debug=True)