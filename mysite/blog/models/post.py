from django.db import models
from django.contrib.auth.models import User

STATUS = (
    (0, 'Draft'),
    (1, 'Publish')
)

# Model criado noa Biblioteca Django Models
class Post(models.Model):# Classe ( Modelo ) que será exportada pelo arquivo __init__.py
    title = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True) # a identificação do post
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blog_post')
    updated_on = models.DateTimeField(auto_now=True)# data de atualização/modificação do conteúdo
    content = models.TextField()
    created_on = models.DateTimeField(auto_now_add =True)# data de quando o post foi criado
    status = models.IntegerField(choices=STATUS, default=0)

    class Meta:
        ordering = ['-created_on']
        abstract = False

    def __str__(self):
        return self.title