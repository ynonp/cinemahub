from django.core.management import call_command
from django.core.management.base import BaseCommand

from movies.models import Movie, Review


class Command(BaseCommand):
    help = "Flush the database and re-seed with fresh data"

    def handle(self, *args, **options):
        self.stdout.write("Flushing database...")
        call_command("flush", "--noinput")

        self.stdout.write("Seeding database...")
        call_command("seed")

        self.stdout.write(self.style.SUCCESS("Replant complete."))
