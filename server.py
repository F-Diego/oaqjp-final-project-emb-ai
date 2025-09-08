from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector
# Inicializar la aplicación Flask
app = Flask("Emotion Detector")

# Ruta principal para renderizar la interfaz HTML
@app.route("/")
def render_index_page():
    """Renderiza la página principal con la interfaz HTML."""
    return render_template("index.html")

@app.route("/emotionDetector")
def detect_emotion():
    """
    Procesa el texto recibido desde la interfaz web,
    ejecuta el análisis de emociones y devuelve una respuesta formateada.
    """
    text_to_analyze = request.args.get('textToAnalyze')

    if not text_to_analyze:
        return "¡Texto inválido! ¡Por favor, inténtalo de nuevo!"

    resultado = emotion_detector(text_to_analyze)

    if resultado.get("dominant_emotion") is None:
        return "¡Texto inválido! ¡Por favor, inténtalo de nuevo!"

    response_text = (
        f"Para la declaración dada, la respuesta del sistema es "
        f"'anger': {resultado['anger']}, "
        f"'disgust': {resultado['disgust']}, "
        f"'fear': {resultado['fear']}, "
        f"'joy': {resultado['joy']} y "
        f"'sadness': {resultado['sadness']}. "
        f"La emoción dominante es {resultado['dominant_emotion']}."
    )

    return response_text

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
