from django.db import migrations
from datetime import datetime

def create_customer_profiles(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Customer = apps.get_model('booking', 'Customer')
    
    for user in User.objects.all():
        Customer.objects.get_or_create(
            user=user,
            defaults={
                'date_of_birth': datetime.now().date(),
                'phone_number': '',
                'address': ''
            }
        )

class Migration(migrations.Migration):
    dependencies = [
        ('booking', '0002_customer_profile_photo'),
    ]

    operations = [
        migrations.RunPython(create_customer_profiles),
    ] 