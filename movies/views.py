import random

from django.db.models import Count
from django.shortcuts import redirect, render

from .models import Movie, Review

SAMPLE_TITLES = [
    "The Lost Horizon",
    "Crimson Tides",
    "Galactic Frontier",
    "Shadow of the Moon",
    "The Last Ember",
    "Iron Resolve",
    "Whispering Pines",
    "Storm Chaser",
    "The Golden Gate",
    "Midnight Express",
    "Desert Storm",
    "Northern Lights",
    "Ocean's Depth",
    "Silver Screen",
    "The Forgotten Path",
    "Burning Sky",
    "Dark Waters",
    "Echo Chamber",
    "The Outer Rim",
    "Red Planet",
]

SAMPLE_DESCRIPTIONS = [
    "An epic adventure across uncharted lands.",
    "A gripping tale of courage and survival.",
    "A sci-fi journey beyond the stars.",
    "A mystery shrouded in darkness and intrigue.",
    "A heartwarming story of love and loss.",
    "A thrilling action-packed blockbuster.",
    "A quiet drama set in a small town.",
    "A suspenseful thriller that keeps you guessing.",
    "A sweeping historical epic.",
    "A comedic romp through unexpected situations.",
]

SAMPLE_REVIEWERS = [
    "Alice Johnson",
    "Bob Smith",
    "Carol White",
    "David Brown",
    "Eva Green",
    "Frank Miller",
    "Grace Lee",
    "Henry Wilson",
    "Isla Turner",
    "Jack Davis",
]

SAMPLE_REVIEW_TEXTS = [
    "Absolutely loved it! A must-watch.",
    "Great film with stunning visuals.",
    "The story was compelling from start to finish.",
    "A slow burn but ultimately rewarding.",
    "Not my favourite, but still enjoyable.",
    "A cinematic masterpiece.",
    "The acting was superb across the board.",
    "An average movie with a few highlights.",
    "Brilliant direction and score.",
    "I would watch this again without hesitation.",
]


def homepage(request):
    movies = Movie.objects.annotate(review_count=Count('reviews')).order_by('-created_at')
    return render(request, 'movies/homepage.html', {'movies': movies})


def add_random_data(request):
    if request.method == 'POST':
        try:
            count = int(request.POST.get('count', 1))
            count = max(1, min(count, 100))
        except (ValueError, TypeError):
            count = 1

        for _ in range(count):
            title = random.choice(SAMPLE_TITLES) + f" {random.randint(1, 999)}"
            movie = Movie.objects.create(
                title=title,
                description=random.choice(SAMPLE_DESCRIPTIONS),
                release_year=random.randint(1970, 2025),
            )
            for _ in range(2):
                Review.objects.create(
                    movie=movie,
                    reviewer_name=random.choice(SAMPLE_REVIEWERS),
                    content=random.choice(SAMPLE_REVIEW_TEXTS),
                    rating=random.randint(1, 10),
                )
        return redirect('homepage')

    return render(request, 'movies/add_random_data.html')
