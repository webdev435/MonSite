from django.contrib import admin
from .models import Cours, MediaCours

# --- Inline pour les médias dans une réalisation ---
class MediaInline(admin.TabularInline):
    model = MediaCours
    extra = 1
    fields = ('media', 'type_media', 'titre', 'ordre')
# --- Admin pour les réalisations ---
@admin.register(Cours)
class CoursAdmin(admin.ModelAdmin):
    inlines = [MediaInline]
    list_display = ('titre',  'slug', 'date_creation')
    prepopulated_fields = {'slug': ('titre',)}