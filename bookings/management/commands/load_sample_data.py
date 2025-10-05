from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from bookings.models import Movie, Show


class Command(BaseCommand):
    help = 'Load sample data for movies and shows'

    def handle(self, *args, **options):
        # Create sample movies
        movies_data = [
            {'title': 'The Dark Knight', 'duration_minutes': 152},
            {'title': 'Inception', 'duration_minutes': 148},
            {'title': 'Interstellar', 'duration_minutes': 169},
            {'title': 'The Matrix', 'duration_minutes': 136},
            {'title': 'Pulp Fiction', 'duration_minutes': 154},
        ]

        movies = []
        for movie_data in movies_data:
            movie, created = Movie.objects.get_or_create(
                title=movie_data['title'],
                defaults={'duration_minutes': movie_data['duration_minutes']}
            )
            movies.append(movie)
            if created:
                self.stdout.write(f'Created movie: {movie.title}')

        # Create sample shows
        screens = ['Screen 1', 'Screen 2', 'Screen 3']
        base_time = timezone.now() + timedelta(hours=2)

        for movie in movies:
            for i, screen in enumerate(screens):
                show_time = base_time + timedelta(hours=i*3, days=movie.id-1)
                show, created = Show.objects.get_or_create(
                    movie=movie,
                    screen_name=screen,
                    date_time=show_time,
                    defaults={'total_seats': 50}
                )
                if created:
                    self.stdout.write(f'Created show: {show}')

        self.stdout.write(
            self.style.SUCCESS('Successfully loaded sample data!')
        )
