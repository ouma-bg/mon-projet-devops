import os
import unittest
from unittest.mock import patch
from app import app

class ApiTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health(self):
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {'status': 'healthy'})

    def test_version_is_read_from_environment(self):
        with patch.dict(os.environ, {'APP_VERSION': 'test-release'}):
            response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['version'], 'test-release')

    def test_unknown_route(self):
        self.assertEqual(self.client.get('/missing').status_code, 404)
