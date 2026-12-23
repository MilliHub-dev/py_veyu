"""
ASGI config for veyu project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.1/howto/deployment/asgi/
"""

import os
import django
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from channels.security.websocket import AllowedHostsOriginValidator

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'veyu.settings')
django.setup()

# Import after Django setup to avoid settings configuration errors
from chat.routing import urlpatterns as chat_urlpatterns
from chat.middleware import ApiTokenAuthMiddleware

import utils.transport
import utils.session
# Initialize ASGI application
application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AllowedHostsOriginValidator(
        ApiTokenAuthMiddleware(
            URLRouter(chat_urlpatterns)
        )
    ),
})

