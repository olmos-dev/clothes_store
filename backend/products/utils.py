import uuid
from django.utils.text import slugify


def generate_product_slug(name):
    """
    Generate a unique slug using product name and UUID.
    """
    unique_code = uuid.uuid4().hex
    return f"{slugify(name)}-{unique_code}"