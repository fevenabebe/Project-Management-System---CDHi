from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()

class Command(BaseCommand):
    help = 'Creates a test user if it does not exist'

    def handle(self, *args, **options):
        email = 'test@cdhi.com'
        username = 'testuser'
        password = 'Cdhi@123'
        
        # Check if user already exists
        if User.objects.filter(email=email).exists():
            self.stdout.write(self.style.WARNING(f'User with email {email} already exists.'))
        else:
            # Create the test user
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name='Test',
                middle_name='CDHI',
                last_name='User',
                is_staff=True,
                is_superuser=True,
                is_active=True
            )
            self.stdout.write(self.style.SUCCESS(f'Successfully created test user!'))
            self.stdout.write(self.style.SUCCESS(f'  Username: {username}'))
            self.stdout.write(self.style.SUCCESS(f'  Email: {email}'))
            self.stdout.write(self.style.SUCCESS(f'  Password: {password}'))
            self.stdout.write(self.style.SUCCESS(f'  User has superuser privileges.'))

