"""Rotas principais do projeto Consulta Fácil."""

from django.contrib import admin
from django.templatetags.static import static
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("", include("core.urls")),
    path("profissionais/", include("profissionais.urls")),
    path("admin/", admin.site.urls),
    path("favicon.ico", RedirectView.as_view(url=static("img/favicon.svg"), permanent=True)),
]

admin.site.site_header = "Consulta Fácil, administração"
admin.site.site_title = "Consulta Fácil"
admin.site.index_title = "Gerenciamento do sistema"
