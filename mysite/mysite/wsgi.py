# ---------- DESCRIÇÂO ----------  
# Contém as configurações de WSGI para o projeto DJango. Basicamente, 
# o script Python usado para ajudar a executar seu servidor de desenvolvimento
# e implementar seu projeto em um ambiente de produção.

"""
WSGI config for mysite project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')

application = get_wsgi_application()
