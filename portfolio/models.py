from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=120, default='Your Name')
    role = models.CharField(max_length=160, default='Educator & Lifelong Learner')
    tagline = models.CharField(max_length=220, default='Inspiring curious minds through meaningful learning.')
    bio = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to='profile/', blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    location = models.CharField(max_length=120, blank=True)
    resume = models.FileField(upload_to='documents/', blank=True)
    linkedin_url = models.URLField(blank=True)
    website_url = models.URLField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name = 'Portfolio profile'
        verbose_name_plural = 'Portfolio profile'
    def __str__(self): return self.name

class Skill(models.Model):
    name = models.CharField(max_length=80)
    level = models.PositiveSmallIntegerField(default=80, help_text='0–100')
    order = models.PositiveSmallIntegerField(default=0)
    class Meta: ordering = ['order', 'name']
    def __str__(self): return self.name

class Education(models.Model):
    qualification = models.CharField(max_length=150)
    institution = models.CharField(max_length=150)
    period = models.CharField(max_length=80, blank=True)
    details = models.TextField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)
    class Meta: ordering = ['order', '-id']
    def __str__(self): return f'{self.qualification} — {self.institution}'

class Experience(models.Model):
    title = models.CharField(max_length=150)
    organization = models.CharField(max_length=150)
    period = models.CharField(max_length=80, blank=True)
    description = models.TextField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)
    class Meta: ordering = ['order', '-id']
    def __str__(self): return f'{self.title} — {self.organization}'

class Project(models.Model):
    title = models.CharField(max_length=150)
    category = models.CharField(max_length=80, blank=True)
    summary = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True)
    project_url = models.URLField(blank=True)
    featured = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0)
    class Meta: ordering = ['order', '-id']
    def __str__(self): return self.title
