from django.urls import path
from . import views

urlpatterns = [
    # pattern | view name | nick name (short name)
    path("", views.index, name="index"),
]
