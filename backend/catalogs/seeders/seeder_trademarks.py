from catalogs.models import Trademark

TRADEMARKS = [
    "Nike",
    "Adidas",
    "Puma",
    "New Balance",
    "Converse",
    "Vans",
    "Levi's",
    "Tommy Hilfiger",
    "Ray-Ban",
    "Oakley",
]

def run():
    for name in TRADEMARKS:
        Trademark.objects.get_or_create(name=name)

    print("Trademarks seeded successfully")

#HOW TO RUN
##python manage.py shell
##from catalogs.seeders.seeder_trademarks import run as trademarks
##trademarks()
