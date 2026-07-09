import csv
from django.core.management.base import BaseCommand
from phones.models import Phone


class Command(BaseCommand):
    def add_arguments(self, parser):
        pass

    def handle(self, *args, **options):
        with open('phones.csv', 'r') as file:
            phones = list(csv.DictReader(file, delimiter=';'))

        for phone in phones:
            lte = phone['lte_exists'].lower() in ['true', '1', 'yes']
            Phone.objects.update_or_create(
                id=int(phone['id']),
                defaults={
                    'name': phone['name'],
                    'image': phone['image'],
                    'price': float(phone['price']),
                    'release_date': phone['release_date'],
                    'lte_exists': lte,
                }
            )

        self.stdout.write(self.style.SUCCESS('Данные из файла CSV успешно перенесены!'))
