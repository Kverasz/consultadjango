from django.core.validators import RegexValidator
from django.db import models


telefone_validator = RegexValidator(
    regex=r"^\(?\d{2}\)?\s?9?\d{4}-?\d{4}$",
    message="Informe o telefone com DDD, por exemplo: (81) 99999-9999.",
)


class Especialidade(models.Model):
    """Especialidade médica oferecida no Consulta Fácil (ex.: Cardiologia)."""

    nome = models.CharField("nome", max_length=80, unique=True)
    descricao = models.CharField("descrição", max_length=200, blank=True)

    class Meta:
        verbose_name = "especialidade"
        verbose_name_plural = "especialidades"
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Profissional(models.Model):
    """Profissional de saúde cadastrado pelo administrador do Consulta Fácil.

    Os pacientes só conseguem agendar consultas com profissionais ativos,
    por isso o administrador pode desativar um cadastro sem apagá-lo.
    """

    nome = models.CharField("nome completo", max_length=120)
    registro = models.CharField(
        "CRM / registro profissional",
        max_length=30,
        unique=True,
        help_text="Formato: conselho-UF e número. Não pode repetir.",
    )
    especialidade = models.ForeignKey(
        Especialidade,
        on_delete=models.PROTECT,
        related_name="profissionais",
        verbose_name="especialidade",
    )
    email = models.EmailField("e-mail", unique=True)
    telefone = models.CharField(
        "telefone", max_length=20, validators=[telefone_validator]
    )
    ativo = models.BooleanField(
        "ativo",
        default=True,
        help_text="Profissionais inativos não aparecem para agendamento.",
    )
    criado_em = models.DateTimeField("cadastrado em", auto_now_add=True)
    atualizado_em = models.DateTimeField("atualizado em", auto_now=True)

    class Meta:
        verbose_name = "profissional"
        verbose_name_plural = "profissionais"
        ordering = ["nome"]

    def __str__(self):
        return f"{self.nome} ({self.especialidade})"
