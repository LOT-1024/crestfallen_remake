import unittest
import app as flask_app

class SpamDetectorTestCase(unittest.TestCase):
    def setUp(self):
        flask_app.app.config['TESTING'] = True
        self.client = flask_app.app.test_client()

    def test_home(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_predict_spam(self):
        response = self.client.post('/predict', data=dict(comment="Check out my channel for free subscribers!"))
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Spam', response.data)

    def test_predict_ham(self):
        response = self.client.post('/predict', data=dict(comment="Great video! Really enjoyed watching this."))
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Not a Spam', response.data)

if __name__ == '__main__':
    unittest.main()
