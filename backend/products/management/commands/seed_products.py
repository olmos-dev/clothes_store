import random
from decimal import Decimal
from django.core.management.base import BaseCommand
from faker import Faker
from products.models import Product
from catalogs.models import Category, Trademark
from products.utils import generate_product_slug

class Command(BaseCommand):
    help = 'Genera 100 productos de ropa con Faker usando bulk_create'

    def handle(self, *args, **kwargs):
        fake = Faker('es_MX')

        # Listas base para construir nombres de ropa
        prendas = [
            'Camiseta', 'Pantalón', 'Vestido', 'Chaqueta', 'Falda',
            'Sudadera', 'Camisa', 'Blusa', 'Abrigo', 'Jersey',
        ]
        atributos = [
            'Algodón', 'Lino', 'Vintage', 'Slim Fit', 'Oversize',
            'Estampado', 'Básico', 'Deportivo', 'Elegante', 'Casual',
        ]

        # Precargar claves foráneas una sola vez
        categorias = list(Category.objects.all())
        marcas = list(Trademark.objects.all())

        productos = []

        for _ in range(100):
            nombre = f"{random.choice(prendas)} {random.choice(atributos)} {fake.word().capitalize()}"

            producto = Product(
                name=nombre,
                description=fake.text(max_nb_chars=200),
                category=random.choice(categorias) if categorias else None,
                trademark=random.choice(marcas) if marcas else None,
                price=Decimal(random.uniform(9.99, 99.99)).quantize(Decimal('0.01')),
                stock=random.randint(1, 20),
                is_active=random.choice([True, False]),
                image=None,
                slug = generate_product_slug(nombre)
            )
            productos.append(producto)

        # Inserción masiva en una sola query
        Product.objects.bulk_create(productos)

        self.stdout.write(self.style.SUCCESS(f'{len(productos)} productos creados correctamente.'))