from django.apps import AppConfig


class FirstappConfig(AppConfig):
    DEFAULT_AUTO_FIELD = 'django_mongodb_backend.fields.ObjectIdAutoField'
    name = 'FirstApp'
