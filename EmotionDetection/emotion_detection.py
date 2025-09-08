import requests  # Importar la biblioteca requests para manejar solicitudes HTTP
import json

# Definir una función llamada emotion_detector que toma una entrada de tipo cadena (text_to_analyse)
def emotion_detector(text_to_analyse):  
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    # Crear un diccionario con el texto a analizar
    myobj = { "raw_document": { "text": text_to_analyse } }  
    # Establecer los encabezados requeridos para la solicitud de API
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    # Enviar una solicitud POST a la API con el texto y los encabezados
    response = requests.post(url, json = myobj, headers=header)  
        # Manejo de errores por código de estado
    if response.status_code in [400, 500]:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    if response.status_code == 200:
        try:
            formatted_response = json.loads(response.text)
            emotions = formatted_response['emotionPredictions'][0]['emotion']
            anger = emotions['anger']
            disgust = emotions['disgust']
            fear = emotions['fear']
            joy = emotions['joy']
            sadness = emotions['sadness']
            scores = {
                'anger': anger,
                'disgust': disgust,
                'fear': fear,
                'joy': joy,
                'sadness': sadness
            }
            dominant_emotion = max(scores, key=scores.get)

            return {
                'anger': anger,
                'disgust': disgust,
                'fear': fear,
                'joy': joy,
                'sadness': sadness,
                'dominant_emotion': dominant_emotion
            }
        except Exception:
            # Error de parsing inesperado
            return {
                'anger': None,
                'disgust': None,
                'fear': None,
                'joy': None,
                'sadness': None,
                'dominant_emotion': None
            }

    # Otro error inesperado
    return {"error": f"Error {response.status_code}: {response.text}"}
