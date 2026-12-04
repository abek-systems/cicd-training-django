from django.test import SimpleTestCase, override_settings
from .course import course_total

class CourseTests(SimpleTestCase):
    def test_total(self):
        self.assertEqual(course_total(2, 5000), 10000)
        self.assertEqual(course_total(1, 5000), 5000)
        self.assertEqual(course_total(100, 0), 0)

    def test_invalid_seats(self):
        for seats in [0, -1, 101, 1.5, True, '2']:
            with self.subTest(seats=seats), self.assertRaises(ValueError):
                course_total(seats, 5000)

    def test_invalid_prices(self):
        for price in [-1, '5000', True]:
            with self.subTest(price=price), self.assertRaises(ValueError):
                course_total(2, price)

    def test_home_and_calculator(self):
        self.assertContains(self.client.get('/'), 'ABEK Systems')
        self.assertContains(self.client.get('/?seats=3'), '15000')
        self.assertContains(self.client.get('/?seats=0'), 'Choose a whole number')

    def test_health_and_release(self):
        self.assertEqual(self.client.get('/health').json(), {'status': 'ok'})
        self.assertIn('commit', self.client.get('/version').json())
        self.assertEqual(self.client.get('/version')['Cache-Control'], 'no-store')

    @override_settings(ALLOWED_HOSTS=['training.example'])
    def test_unknown_host_rejected(self):
        self.assertEqual(self.client.get('/', HTTP_HOST='attacker.example').status_code, 400)

    def test_missing_route(self):
        self.assertEqual(self.client.get('/missing').status_code, 404)
