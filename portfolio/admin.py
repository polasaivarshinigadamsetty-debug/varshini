from django.contrib import admin
from .models import Education, Experience, Profile, Project, Skill

admin.site.site_header = 'Portfolio content manager'
admin.site.site_title = 'Portfolio Admin'
admin.site.index_title = 'Update your public portfolio'

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = [('Introduction', {'fields': ('name', 'role', 'tagline', 'bio', 'profile_picture')}),
                 ('Contact', {'fields': ('email', 'phone', 'location')}),
                 ('Links & files', {'fields': ('resume', 'linkedin_url', 'website_url')})]
    def has_add_permission(self, request): return not Profile.objects.exists()

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'level', 'order')
    list_editable = ('level', 'order')
    ordering = ('order', 'name')

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('qualification', 'institution', 'period', 'order')
    list_editable = ('order',)

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('title', 'organization', 'period', 'order')
    list_editable = ('order',)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'featured', 'order')
    list_editable = ('featured', 'order')
    list_filter = ('featured', 'category')
