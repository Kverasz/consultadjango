from django.shortcuts import render

from profissionais.models import Especialidade, Profissional


def inicio(request):
    """Página inicial do Consulta Fácil com atalhos para as telas do projeto."""

    contexto = {
        "total_profissionais": Profissional.objects.filter(ativo=True).count(),
        "total_especialidades": Especialidade.objects.count(),
    }
    return render(request, "core/inicio.html", contexto)
