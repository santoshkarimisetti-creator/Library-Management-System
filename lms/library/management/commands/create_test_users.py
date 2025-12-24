from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from library.models import StudentExtra


class Command(BaseCommand):
    help = 'Create test users and students for local development'

    def handle(self, *args, **options):
        # Create admin user
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_user(
                username='admin',
                password='admin123',
                first_name='Admin',
                last_name='User',
                is_staff=True,
                is_superuser=True
            )
            self.stdout.write(self.style.SUCCESS(f'Created admin user: admin / admin123'))
        else:
            self.stdout.write(self.style.WARNING('Admin user already exists'))

        # Create test students
        students_data = [
            {'username': 'john', 'password': 'john123', 'first_name': 'John', 'last_name': 'Doe', 'enrollment': 'ST001', 'branch': 'Computer Science'},
            {'username': 'jane', 'password': 'jane123', 'first_name': 'Jane', 'last_name': 'Smith', 'enrollment': 'ST002', 'branch': 'Electronics'},
            {'username': 'bob', 'password': 'bob123', 'first_name': 'Bob', 'last_name': 'Johnson', 'enrollment': 'ST003', 'branch': 'Mechanical'},
        ]

        for student_data in students_data:
            if not User.objects.filter(username=student_data['username']).exists():
                user = User.objects.create_user(
                    username=student_data['username'],
                    password=student_data['password'],
                    first_name=student_data['first_name'],
                    last_name=student_data['last_name']
                )
                StudentExtra.objects.create(
                    user=user,
                    enrollment=student_data['enrollment'],
                    branch=student_data['branch']
                )
                self.stdout.write(self.style.SUCCESS(
                    f"Created student: {student_data['username']} / {student_data['password']} "
                    f"[{student_data['enrollment']}]"
                ))
            else:
                self.stdout.write(self.style.WARNING(f"Student {student_data['username']} already exists"))

        self.stdout.write(self.style.SUCCESS('\nAll test users created successfully!'))
        self.stdout.write(self.style.SUCCESS('\nLogin credentials:'))
        self.stdout.write('Admin: admin / admin123')
        self.stdout.write('Students: john/john123, jane/jane123, bob/bob123')
