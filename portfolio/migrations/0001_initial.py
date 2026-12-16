from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Education',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                    ('qualification', models.CharField(max_length=150)), ('institution', models.CharField(max_length=150)),
                    ('period', models.CharField(blank=True, max_length=80)), ('details', models.TextField(blank=True)),
                    ('order', models.PositiveSmallIntegerField(default=0))],
            options={'ordering': ['order', '-id']},
        ),
        migrations.CreateModel(
            name='Experience',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                    ('title', models.CharField(max_length=150)), ('organization', models.CharField(max_length=150)),
                    ('period', models.CharField(blank=True, max_length=80)), ('description', models.TextField(blank=True)),
                    ('order', models.PositiveSmallIntegerField(default=0))],
            options={'ordering': ['order', '-id']},
        ),
        migrations.CreateModel(
            name='Profile',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                    ('name', models.CharField(default='Your Name', max_length=120)),
                    ('role', models.CharField(default='Educator & Lifelong Learner', max_length=160)),
                    ('tagline', models.CharField(default='Inspiring curious minds through meaningful learning.', max_length=220)),
                    ('bio', models.TextField(blank=True)), ('profile_picture', models.ImageField(blank=True, upload_to='profile/')),
                    ('email', models.EmailField(blank=True, max_length=254)), ('phone', models.CharField(blank=True, max_length=40)),
                    ('location', models.CharField(blank=True, max_length=120)), ('resume', models.FileField(blank=True, upload_to='documents/')),
                    ('linkedin_url', models.URLField(blank=True)), ('website_url', models.URLField(blank=True)),
                    ('updated_at', models.DateTimeField(auto_now=True))],
            options={'verbose_name': 'Portfolio profile', 'verbose_name_plural': 'Portfolio profile'},
        ),
        migrations.CreateModel(
            name='Project',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                    ('title', models.CharField(max_length=150)), ('category', models.CharField(blank=True, max_length=80)),
                    ('summary', models.TextField()), ('image', models.ImageField(blank=True, upload_to='projects/')),
                    ('project_url', models.URLField(blank=True)), ('featured', models.BooleanField(default=True)),
                    ('order', models.PositiveSmallIntegerField(default=0))],
            options={'ordering': ['order', '-id']},
        ),
        migrations.CreateModel(
            name='Skill',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                    ('name', models.CharField(max_length=80)),
                    ('level', models.PositiveSmallIntegerField(default=80, help_text='0–100')),
                    ('order', models.PositiveSmallIntegerField(default=0))],
            options={'ordering': ['order', 'name']},
        ),
    ]
