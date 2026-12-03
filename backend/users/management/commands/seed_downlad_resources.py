"""
Management command de Django.

Ubicación:  <tu_app>/management/commands/descargar_imagenes.py

Descarga las imágenes de cada categoría de dummyjson.com en su propia carpeta:

    Downloads/clothes_store_resource/
    ├── mens-shirts/
    ├── mens-shoes/
    ├── tops/
    └── ...

Uso:
    python manage.py descargar_imagenes
    python manage.py descargar_imagenes --categorias mens-shirts tops
    python manage.py descargar_imagenes --todas-las-imagenes
    python manage.py descargar_imagenes --destino "D:\\mis_imagenes"
"""

import re
from pathlib import Path
from urllib.parse import urlparse

import requests
from django.core.management.base import BaseCommand

API_CATEGORIA = "https://dummyjson.com/products/category/{categoria}?limit=0"
DESTINO_POR_DEFECTO = Path.home() / "Downloads" / "clothes_store_resource"
TIMEOUT = 30  # segundos

CATEGORIAS = {
    # Hombre
    "mens-shirts": "Camisas y playeras",
    "mens-shoes": "Zapatos y tenis",
    "mens-watches": "Relojes",
    # Mujer
    "womens-dresses": "Vestidos",
    "tops": "Blusas, camisetas y tops",
    "womens-shoes": "Zapatos y calzado",
    "womens-bags": "Bolsos y carteras",
    "womens-jewellery": "Joyería",
    "womens-watches": "Relojes",
    # Accesorios generales
    "sunglasses": "Lentes de sol",
}


def limpiar_nombre(texto: str) -> str:
    """Convierte un título en un nombre de archivo válido para Windows."""
    texto = re.sub(r'[<>:"/\\|?*&]', "", texto)
    texto = re.sub(r"\s+", "-", texto.strip())
    return texto.lower()


class Command(BaseCommand):
    help = (
        "Descarga las imágenes de los productos por categoría de dummyjson.com, "
        "una carpeta por categoría, dentro de Descargas/clothes_store_resource."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--destino",
            type=str,
            default=str(DESTINO_POR_DEFECTO),
            help=f"Carpeta base de destino (por defecto: {DESTINO_POR_DEFECTO})",
        )
        parser.add_argument(
            "--categorias",
            nargs="+",
            choices=list(CATEGORIAS),
            default=None,
            help="Solo estas categorías (por defecto: todas las de la lista).",
        )
        parser.add_argument(
            "--todas-las-imagenes",
            action="store_true",
            help="Descargar todas las imágenes de cada producto "
            "(por defecto solo la primera).",
        )

    def handle(self, *args, **options):
        base = Path(options["destino"])
        categorias = options["categorias"] or list(CATEGORIAS)
        todas = options["todas_las_imagenes"]

        base.mkdir(parents=True, exist_ok=True)
        self.stdout.write(f"Carpeta base: {base}")
        self.stdout.write(
            "Modo: todas las imágenes de cada producto"
            if todas
            else "Modo: solo la primera imagen de cada producto"
        )

        sesion = requests.Session()
        total = {"descargadas": 0, "existentes": 0, "errores": 0}

        for categoria in categorias:
            resultado = self.procesar_categoria(sesion, base, categoria, todas)
            for clave, valor in resultado.items():
                total[clave] += valor

        self.stdout.write(
            self.style.SUCCESS(
                f"\nListo. Descargadas: {total['descargadas']} | "
                f"Ya existían: {total['existentes']} | Errores: {total['errores']}"
            )
        )

    def procesar_categoria(self, sesion, base, categoria, todas):
        """Descarga las imágenes de una categoría en base/<categoria>/."""
        resultado = {"descargadas": 0, "existentes": 0, "errores": 0}

        self.stdout.write(
            self.style.MIGRATE_HEADING(f"\n== {categoria} ({CATEGORIAS[categoria]}) ==")
        )

        try:
            respuesta = sesion.get(
                API_CATEGORIA.format(categoria=categoria), timeout=TIMEOUT
            )
            respuesta.raise_for_status()
            productos = respuesta.json()["products"]
        except (requests.RequestException, KeyError, ValueError) as e:
            self.stderr.write(self.style.ERROR(f"[!] No se pudo leer {categoria}: {e}"))
            resultado["errores"] += 1
            return resultado

        carpeta = base / categoria
        carpeta.mkdir(parents=True, exist_ok=True)
        self.stdout.write(f"Productos: {len(productos)}")

        for producto in productos:
            imagenes = producto.get("images") or []
            if not todas:
                imagenes = imagenes[:1]

            for numero, url in enumerate(imagenes, start=1):
                extension = Path(urlparse(url).path).suffix or ".webp"
                # En el CDN las imágenes se llaman 1.webp, 2.webp... para todos los
                # productos, por eso uso id + título + número para no sobrescribir.
                nombre = (
                    f"{producto['id']:03d}_{limpiar_nombre(producto['title'])}"
                    f"_{numero}{extension}"
                )
                ruta = carpeta / nombre

                if ruta.exists():
                    resultado["existentes"] += 1
                    self.stdout.write(f"[=] Ya existe: {nombre}")
                    continue

                try:
                    img = sesion.get(url, timeout=TIMEOUT)
                    img.raise_for_status()
                    ruta.write_bytes(img.content)
                    resultado["descargadas"] += 1
                    self.stdout.write(self.style.SUCCESS(f"[+] Descargada: {nombre}"))
                except requests.RequestException as e:
                    resultado["errores"] += 1
                    self.stderr.write(self.style.ERROR(f"[!] Error con {nombre}: {e}"))

        return resultado
