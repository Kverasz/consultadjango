from django.contrib import admin

from .models import Especialidade, Profissional


@admin.register(Especialidade)
class EspecialidadeAdmin(admin.ModelAdmin):
    list_display = ("nome", "descricao")
    search_fields = ("nome",)


@admin.register(Profissional)
class ProfissionalAdmin(admin.ModelAdmin):
    list_display = ("nome", "registro", "especialidade", "telefone", "ativo", "criado_em")
    list_filter = ("ativo", "especialidade")
    search_fields = ("nome", "registro", "email")
    list_editable = ("ativo",)
