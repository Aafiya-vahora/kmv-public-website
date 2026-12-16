from django.core.management.base import BaseCommand
from apps.public.models import Service

SERVICES = [
    ('First Time Buyer (FTB)',
     'Step-by-step support to get your first home, from deposit planning to completion.', 1),
    ('Remortgage',
     'Compare better deals when your fixed rate ends and cut your monthly payments.', 2),
    ('Buy-to-Let (BTL)',
     'Mortgage advice for landlords and property investors, including limited company lets.', 3),
    ('Protection',
     'Life cover, critical illness and income protection to safeguard your home and family.', 4),
]


class Command(BaseCommand):
    help = 'Add the 4 featured mortgage services'

    def handle(self, *args, **options):
        for title, description, order in SERVICES:
            Service.objects.update_or_create(
                title=title,
                defaults={'description': description, 'order': order, 'is_featured': True},
            )
        self.stdout.write(self.style.SUCCESS('4 services added'))