
from django.db import models
from django.utils.text import slugify


class Cours(models.Model):
    titre = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)  
    
    
    def __str__(self):
            return self.titre



class MediaCours(models.Model):
    cours = models.ForeignKey(Cours, on_delete=models.CASCADE, related_name='medias')
    media = models.FileField(upload_to='cours/')
    TYPE_MEDIA = [
        ('image', 'Image'),
        ('video', 'Vidéo'),
        ('pdf', 'Document PDF'),
    ]
    type_media = models.CharField(max_length=10, choices=TYPE_MEDIA)
    titre = models.CharField(max_length=255, blank=True, null=True)
    ordre = models.PositiveIntegerField(default=0)  # Pour trier les vidéos/pdf

    class Meta:
        ordering = ['ordre']

    def __str__(self):
        return f"{self.type_media} de {self.cours.titre} - Ordre {self.ordre}"
