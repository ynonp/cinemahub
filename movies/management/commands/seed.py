from django.core.management.base import BaseCommand

from movies.models import Movie, Review

SEED_DATA = [
    {
        "title": "The Grand Illusion",
        "description": "A classic war film exploring class and humanity amid the chaos of World War I.",
        "release_year": 1937,
        "reviews": [
            {"reviewer_name": "Alice Johnson", "content": "A timeless masterpiece that transcends its era.", "rating": 10},
            {"reviewer_name": "Bob Smith", "content": "Beautifully acted and deeply moving.", "rating": 9},
            {"reviewer_name": "Carol White", "content": "One of the greatest films ever made.", "rating": 10},
            {"reviewer_name": "David Brown", "content": "Thought-provoking and utterly compelling.", "rating": 9},
        ],
    },
    {
        "title": "Neon Horizon",
        "description": "A futuristic sci-fi thriller set in a sprawling cyberpunk city of the 22nd century.",
        "release_year": 2022,
        "reviews": [
            {"reviewer_name": "Eva Green", "content": "Stunning visuals and a gripping storyline.", "rating": 8},
            {"reviewer_name": "Frank Miller", "content": "A worthy addition to the sci-fi genre.", "rating": 7},
            {"reviewer_name": "Grace Lee", "content": "The world-building is second to none.", "rating": 9},
            {"reviewer_name": "Henry Wilson", "content": "Fast-paced and thoroughly entertaining.", "rating": 8},
        ],
    },
    {
        "title": "Whispers in the Wind",
        "description": "A tender romantic drama following two strangers who meet by chance in a small coastal village.",
        "release_year": 2019,
        "reviews": [
            {"reviewer_name": "Isla Turner", "content": "Heartfelt and beautifully shot.", "rating": 8},
            {"reviewer_name": "Jack Davis", "content": "A quiet gem that deserves more attention.", "rating": 9},
            {"reviewer_name": "Alice Johnson", "content": "The chemistry between the leads is wonderful.", "rating": 8},
            {"reviewer_name": "Bob Smith", "content": "A gentle, moving story told with grace.", "rating": 9},
        ],
    },
]


class Command(BaseCommand):
    help = "Seed the database with 3 movies and 4 reviews each"

    def handle(self, *args, **options):
        for movie_data in SEED_DATA:
            movie, created = Movie.objects.get_or_create(
                title=movie_data["title"],
                defaults={
                    "description": movie_data["description"],
                    "release_year": movie_data["release_year"],
                },
            )
            if created:
                for review_data in movie_data["reviews"]:
                    Review.objects.create(movie=movie, **review_data)
                self.stdout.write(self.style.SUCCESS(f"Created movie: {movie.title}"))
            else:
                self.stdout.write(f"Movie already exists: {movie.title}")

        self.stdout.write(self.style.SUCCESS("Seeding complete."))
