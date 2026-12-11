import random
import string
from datetime import datetime


def generate_order_folio():
  date = datetime.now().strftime("%Y%m%d")
  code = "".join(random.choices(string.ascii_uppercase + string.digits, k=4))
  
  return f"ORD-{date}-{code}"