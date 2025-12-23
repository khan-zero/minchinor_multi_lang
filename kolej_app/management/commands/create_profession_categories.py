from django.core.management.base import BaseCommand
from kolej_app.models import ProfessionCategory

class Command(BaseCommand):
    help = 'Creates initial profession categories: Modern and Technical'

    def handle(self, *args, **options):
        categories_to_create = ['Modern', 'Technical']
        for category_name in categories_to_create:
            category, created = ProfessionCategory.objects.get_or_create(name=category_name)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created profession category: {category.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Profession category already exists: {category.name}'))