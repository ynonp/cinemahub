from django.test import TestCase
from django.urls import reverse

from .models import Movie, Review


class MovieModelTest(TestCase):
    def test_create_movie(self):
        movie = Movie.objects.create(title="Test Movie", description="A test.", release_year=2020)
        self.assertEqual(str(movie), "Test Movie")

    def test_create_review(self):
        movie = Movie.objects.create(title="Test Movie", description="A test.", release_year=2020)
        review = Review.objects.create(movie=movie, reviewer_name="Tester", content="Great!", rating=9)
        self.assertIn("Tester", str(review))
        self.assertIn("Test Movie", str(review))


class HomepageViewTest(TestCase):
    def setUp(self):
        self.movie = Movie.objects.create(title="Alpha", description="Desc", release_year=2021)
        Review.objects.create(movie=self.movie, reviewer_name="Alice", content="Nice", rating=8)
        Review.objects.create(movie=self.movie, reviewer_name="Bob", content="Good", rating=7)

    def test_homepage_status(self):
        response = self.client.get(reverse('homepage'))
        self.assertEqual(response.status_code, 200)

    def test_homepage_shows_movies(self):
        response = self.client.get(reverse('homepage'))
        self.assertContains(response, "Alpha")

    def test_homepage_shows_review_count(self):
        response = self.client.get(reverse('homepage'))
        self.assertContains(response, "2 review")


class AddRandomDataViewTest(TestCase):
    def test_get_form(self):
        response = self.client.get(reverse('add_random_data'))
        self.assertEqual(response.status_code, 200)

    def test_post_creates_movies_and_reviews(self):
        response = self.client.post(reverse('add_random_data'), {'count': '3'})
        self.assertRedirects(response, reverse('homepage'))
        self.assertEqual(Movie.objects.count(), 3)
        self.assertEqual(Review.objects.count(), 6)

    def test_post_invalid_count_defaults_to_one(self):
        self.client.post(reverse('add_random_data'), {'count': 'abc'})
        self.assertEqual(Movie.objects.count(), 1)


class SeedCommandTest(TestCase):
    def test_seed_creates_three_movies_with_four_reviews(self):
        from django.core.management import call_command
        call_command('seed', verbosity=0)
        self.assertEqual(Movie.objects.count(), 3)
        for movie in Movie.objects.all():
            self.assertEqual(movie.reviews.count(), 4)
