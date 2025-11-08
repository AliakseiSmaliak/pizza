from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0001_initial'),
    ]

    operations = [
        migrations.RenameField(
            model_name='pizzamodel',
            old_name='category',
            new_name='category',
        ),
    ]
