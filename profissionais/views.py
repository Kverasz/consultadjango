from django.contrib import messages
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import FiltroProfissionalForm, ProfissionalForm
from .models import Especialidade, Profissional


def lista_profissionais(request):
    """Tela principal: cadastra (POST) e consulta (GET) profissionais."""

    if request.method == "POST":
        form = ProfissionalForm(request.POST)
        if form.is_valid():
            profissional = form.save()
            messages.success(
                request, f"Profissional {profissional.nome} cadastrado com sucesso."
            )
            # Padrão Post/Redirect/Get: evita cadastro duplicado ao recarregar a página
            return redirect("profissionais:lista")
        messages.error(request, "Não foi possível cadastrar. Confira os campos destacados.")
    else:
        form = ProfissionalForm()

    # Consulta ao banco com os filtros escolhidos na tela
    filtro = FiltroProfissionalForm(request.GET or None)
    profissionais = Profissional.objects.select_related("especialidade")

    if filtro.is_valid():
        busca = filtro.cleaned_data.get("busca")
        especialidade = filtro.cleaned_data.get("especialidade")
        status = filtro.cleaned_data.get("status")

        if busca:
            profissionais = profissionais.filter(
                Q(nome__icontains=busca) | Q(registro__icontains=busca)
            )
        if especialidade:
            profissionais = profissionais.filter(especialidade=especialidade)
        if status == "ativos":
            profissionais = profissionais.filter(ativo=True)
        elif status == "inativos":
            profissionais = profissionais.filter(ativo=False)

    filtros_ativos = bool(filtro.is_bound and any(request.GET.get(c) for c in filtro.fields))

    # Indicadores calculados direto no banco (COUNT / GROUP BY)
    totais = Profissional.objects.aggregate(
        total=Count("id"),
        ativos=Count("id", filter=Q(ativo=True)),
        inativos=Count("id", filter=Q(ativo=False)),
    )
    por_especialidade = (
        Especialidade.objects.annotate(qtd=Count("profissionais"))
        .filter(qtd__gt=0)
        .order_by("-qtd", "nome")
    )
    maior_qtd = por_especialidade[0].qtd if por_especialidade else 0

    contexto = {
        "form": form,
        "filtro": filtro,
        "profissionais": profissionais,
        "filtros_ativos": filtros_ativos,
        "totais": totais,
        "por_especialidade": por_especialidade,
        "maior_qtd": maior_qtd,
    }
    return render(request, "profissionais/lista.html", contexto)


def editar_profissional(request, pk):
    """Edita os dados de um profissional já cadastrado."""

    profissional = get_object_or_404(Profissional, pk=pk)
    nome_atual = profissional.nome  # guardado antes da validação alterar a instância

    if request.method == "POST":
        form = ProfissionalForm(request.POST, instance=profissional)
        if form.is_valid():
            form.save()
            messages.success(request, f"Dados de {profissional.nome} atualizados.")
            return redirect("profissionais:lista")
        messages.error(request, "Não foi possível salvar. Confira os campos destacados.")
    else:
        form = ProfissionalForm(instance=profissional)

    return render(
        request,
        "profissionais/editar.html",
        {"form": form, "profissional": profissional, "nome_atual": nome_atual},
    )


@require_POST
def alternar_status(request, pk):
    """Ativa ou desativa o profissional sem apagar o cadastro."""

    profissional = get_object_or_404(Profissional, pk=pk)
    profissional.ativo = not profissional.ativo
    profissional.save(update_fields=["ativo", "atualizado_em"])

    situacao = "ativado" if profissional.ativo else "desativado"
    messages.info(request, f"{profissional.nome} foi {situacao}.")
    return _voltar_para_lista(request)


@require_POST
def excluir_profissional(request, pk):
    """Remove o profissional do banco de dados."""

    profissional = get_object_or_404(Profissional, pk=pk)
    nome = profissional.nome
    profissional.delete()
    messages.warning(request, f"{nome} foi excluído do sistema.")
    return _voltar_para_lista(request)


def _voltar_para_lista(request):
    """Volta para a listagem mantendo os filtros, aceitando só URLs do próprio site."""

    destino = request.POST.get("next", "")
    if destino and url_has_allowed_host_and_scheme(
        destino, allowed_hosts={request.get_host()}, require_https=request.is_secure()
    ):
        return redirect(destino)
    return redirect("profissionais:lista")
