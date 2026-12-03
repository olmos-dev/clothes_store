from catalogs.models import Category

CATEGORIES = [
    "Tennis",
    "Running",
    "Casual Shoes",
    "Boots",
    "Sandals",
    "Shirts",
    "T-Shirts",
    "Jeans",
    "Jackets",
    "Sunglasses",
]

def run():
    for name in CATEGORIES:
        Category.objects.get_or_create(name=name)

    print("Categories seeded successfully")
    
#HOW TO RUN
##python manage.py shell
##from catalogs.seeders.seeder_categories import run
##run()
