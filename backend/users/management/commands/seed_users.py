from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = 'Crea 3 perfiles de usuario de prueba'

    def handle(self, *args, **options):
        User = get_user_model()
        
        # Definimos los datos que quieres crear
        # Ajusta los campos según tu CustomUser (ej. si usas 'username' además del email)
        usuarios_a_crear = [
            {'username':'user1','email': 'user1@mail.com', 'password': '123', 'is_superuser':True, 'is_staff':True, 'first_name':'Luis', 'last_name':'Gonzalez', 'address':'Av. Insurgentes Sur 1458, Col. Actipan, Alcaldía Benito Juárez, 03230 Ciudad de México, CDMX'},
            {'username':'user2','email': 'user2@mail.com', 'password': '123', 'is_superuser':False, 'is_staff':False, 'first_name':'Ana', 'last_name':'Paez','address':'Calle Morelos 214, Col. Centro, 64000 Monterrey, N.L.'},
            {'username':'user3','email': 'user3@mail.com', 'password': '123', 'is_superuser':False, 'is_staff':False, 'first_name':'Alfredo', 'last_name':'Lagun', 'address':'Av. Chapultepec Sur 480, Col. Americana, 44160 Guadalajara, Jal.'},
        ]

        for data in usuarios_a_crear:
            email = data['email']
            password = data['password']
            username = data['username']
            is_superuser = data['is_superuser']
            first_name = data['first_name']
            last_name = data['last_name']
            address = data['address']
            is_staff = data['is_staff']
            

            # Verificamos si ya existe para evitar errores de duplicado
            if User.objects.filter(email=email).exists():
                self.stdout.write(self.style.WARNING(f'El usuario {email} ya existe. Saltando...'))
                continue

            # IMPORTANTE: Usamos create_user para que el password se hashee
            # Si tu modelo usa email como USERNAME_FIELD, esto funcionará directo.
            # Si tu modelo tiene un campo 'username' obligatorio, deberás pasarlo también.
            try:
                user = User.objects.create_user(
                  email=email, 
                  password=password, 
                  username=username, 
                  is_superuser=is_superuser, 
                  first_name = first_name, 
                  last_name = last_name,
                  address = address,
                  is_staff = is_staff
                )
                self.stdout.write(self.style.SUCCESS(f'Usuario {email} creado correctamente.'))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Error al crear {email}: {str(e)}'))

        self.stdout.write(self.style.SUCCESS('Proceso de seeding finalizado.'))