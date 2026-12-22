import json

from django.conf import settings
from django.test import SimpleTestCase


class ImageApiTests(SimpleTestCase):
    def test_list_matches_data_file(self):
        response = self.client.get('/api/images/')
        self.assertEqual(response.status_code, 200)
        expected = json.loads((settings.BASE_DIR / 'data.json').read_text(encoding='utf-8'))
        self.assertEqual(response.json(), expected)

    def test_every_image_has_title_and_dzi_url(self):
        for image in self.client.get('/api/images/').json():
            with self.subTest(image=image['title']):
                self.assertTrue(image['title'])
                self.assertTrue(image['url'].endswith('.dzi'))

    def test_other_origins_can_read_the_api(self):
        response = self.client.get('/api/images/', headers={'Origin': 'https://example.com'})
        self.assertEqual(response.headers['Access-Control-Allow-Origin'], '*')

    def test_home_page(self):
        self.assertEqual(self.client.get('/').status_code, 200)
