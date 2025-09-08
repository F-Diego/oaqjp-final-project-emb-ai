from EmotionDetection.emotion_detection import emotion_detector
import unittest
class TestEmotionDetector(unittest.TestCase):
    def test_alegria(self):
        resultado = emotion_detector("I'm glad this happened")
        self.assertEqual(resultado['dominant_emotion'], 'joy')
    def test_enojo(self):
        resultado = emotion_detector("I'm really angry about this")
        self.assertEqual(resultado['dominant_emotion'], 'anger')
    def test_desagrado(self):
        resultado = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(resultado['dominant_emotion'], 'disgust')
    def test_tristeza(self):
        resultado = emotion_detector("I'm so sad about this")
        self.assertEqual(resultado['dominant_emotion'], 'sadness')
    def test_miedo(self):
        resultado = emotion_detector("I'm very afraid this will happen")
        self.assertEqual(resultado['dominant_emotion'], 'fear')

if __name__ == '__main__':
    unittest.main()
