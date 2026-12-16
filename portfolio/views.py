from django.shortcuts import render
from .models import Education, Experience, Profile, Project, Skill

def home(request):
    return render(request, 'portfolio/home.html', {
        'profile': Profile.objects.first(),
        'skills': Skill.objects.all(),
        'education': Education.objects.all(),
        'experience': Experience.objects.all(),
        'projects': Project.objects.filter(featured=True),
    })
