from django.urls import path

from . import views

app_name = "profissionais"

urlpatterns = [
    path("", views.lista_profissionais, name="lista"),
    path("<int:pk>/editar/", views.editar_profissional, name="editar"),
    path("<int:pk>/status/", views.alternar_status, name="alternar_status"),
    path("<int:pk>/excluir/", views.excluir_profissional, name="excluir"),
]
