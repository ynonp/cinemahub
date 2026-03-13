# CinemaHub

A Django web application for managing and browsing movies with reviews.

## Features

- **Movie Catalog**: Browse movies sorted by creation date
- **Reviews**: Each movie can have multiple reviews with ratings (1-10)
- **Random Data Generator**: Generate test movies with random data via a web form
- **Seed Command**: Populate the database with sample movies and reviews via CLI

## Project Structure

```
cinemahub/
├── cinemahub/              # Django project settings
│   ├── settings.py         # Configuration settings
│   ├── urls.py             # Main URL routing
│   ├── wsgi.py             # WSGI application
│   └── asgi.py             # ASGI application
├── movies/                 # Main application
│   ├── models.py           # Movie and Review models
│   ├── views.py            # View handlers
│   ├── urls.py             # App URL routing
│   ├── templates/          # HTML templates
│   ├── management/         # Custom management commands
│   │   └── commands/
│   │       └── seed.py     # Database seeding command
│   └── migrations/         # Database migrations
├── manage.py               # Django management script
└── db.sqlite3              # SQLite database (created after migrations)
```

## Requirements

- Python 3.8+
- Django 6.0+

## Installation

1. **Navigate to the project directory**:
   ```bash
   cd /path/to/cinemahub
   ```

2. **Install dependencies** (if you have a requirements file):
   ```bash
   pip install -r requirements.txt
   ```

3. **Run database migrations**:
   ```bash
   python manage.py migrate
   ```

## Usage

### Start the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

### Seed the Database

Populate the database with 3 sample movies and 4 reviews each:

```bash
python manage.py seed
```

This creates:
- "The Grand Illusion" (1937)
- "Neon Horizon" (2022)
- "Whispers in the Wind" (2019)

Each movie comes with 4 reviews from different reviewers.

### Replant (Flush + Seed)

Flush all data and re-seed with fresh data in one command:

```bash
python manage.py replant
```

This is equivalent to running `flush` followed by `seed`.

### Replant (Flush + Seed)

Completely reset the database and re-seed with fresh data:

```bash
python manage.py replant
```

This command flushes all data from the database and then runs the seed command.

### Add Random Test Data

Visit the random data form at `http://127.0.0.1:8000/add_random_data/` to generate test movies:

1. Enter a count (1-100)
2. Submit the form to generate random movies with 2 reviews each

### Browse Movies

The homepage at `http://127.0.0.1:8000/` displays all movies sorted by creation date, showing:
- Movie title
- Description
- Release year
- Number of reviews

## Models

### Movie

| Field | Type | Description |
|-------|------|-------------|
| title | CharField(200) | Movie title |
| description | TextField | Movie description |
| release_year | IntegerField | Year released (1888-2100) |
| created_at | DateTimeField | Auto-set on creation |

### Review

| Field | Type | Description |
|-------|------|-------------|
| movie | ForeignKey | Reference to Movie |
| reviewer_name | CharField(100) | Reviewer name |
| content | TextField | Review text |
| rating | IntegerField | Rating 1-10 |
| created_at | DateTimeField | Auto-set on creation |

## Admin Interface

Access the Django admin at `http://127.0.0.1:8000/admin/`:

1. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```

2. Log in and manage movies and reviews through the admin interface.

## Development

### Running Tests

```bash
python manage.py test movies
```

### Reset Database

To reset the database:

```bash
rm db.sqlite3
python manage.py migrate
python manage.py seed
```

## API Endpoints

| URL | Method | Description |
|-----|--------|-------------|
| `/` | GET | Homepage - list all movies |
| `/add_random_data/` | GET/POST | Form to generate random test data |

## License

This project is for educational purposes.
