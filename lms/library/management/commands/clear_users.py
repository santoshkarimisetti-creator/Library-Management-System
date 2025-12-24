from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from library.models import StudentExtra, IssuedBook


class Command(BaseCommand):
    help = 'Clear all users, students, and issued books from the database'

    def handle(self, *args, **options):
        # Delete all issued books first
        issued_count = IssuedBook.objects.count()
        IssuedBook.objects.all().delete()
        self.stdout.write(self.style.SUCCESS(f'Deleted {issued_count} issued books'))

        # Delete all students
        student_count = StudentExtra.objects.count()
        StudentExtra.objects.all().delete()
        self.stdout.write(self.style.SUCCESS(f'Deleted {student_count} students'))

        # Delete all users
        user_count = User.objects.count()
        User.objects.all().delete()
        self.stdout.write(self.style.SUCCESS(f'Deleted {user_count} users (including admins)'))

        self.stdout.write(self.style.SUCCESS('All users, students, and issued books have been cleared!'))
