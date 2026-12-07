from django import forms

from .models import Especialidade, Profissional


class ProfissionalForm(forms.ModelForm):
    """Formulário de cadastro e edição de profissional."""

    class Meta:
        model = Profissional
        fields = ["nome", "registro", "especialidade", "email", "telefone", "ativo"]
        widgets = {
            "nome": forms.TextInput(
                attrs={"placeholder": "Ex.: Ana Beatriz Souza", "autocomplete": "name"}
            ),
            "registro": forms.TextInput(attrs={"placeholder": "Ex.: CRM-PE 123456"}),
            "email": forms.EmailInput(
                attrs={"placeholder": "nome@clinica.com.br", "autocomplete": "email"}
            ),
            "telefone": forms.TextInput(
                attrs={
                    "placeholder": "(81) 99999-9999",
                    "inputmode": "tel",
                    "autocomplete": "tel",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["especialidade"].empty_label = "Selecione a especialidade"

    def clean_nome(self):
        return " ".join(self.cleaned_data["nome"].split())

    def clean_registro(self):
        # Padroniza o registro para evitar duplicados como "crm-pe 1" e "CRM-PE 1"
        return " ".join(self.cleaned_data["registro"].upper().split())

    def clean_email(self):
        return self.cleaned_data["email"].strip().lower()


class FiltroProfissionalForm(forms.Form):
    """Filtros da listagem (enviados por GET)."""

    STATUS_CHOICES = [
        ("", "Todos"),
        ("ativos", "Somente ativos"),
        ("inativos", "Somente inativos"),
    ]

    busca = forms.CharField(
        label="Buscar por nome ou CRM",
        required=False,
        widget=forms.TextInput(attrs={"placeholder": "Digite um nome ou CRM"}),
    )
    especialidade = forms.ModelChoiceField(
        label="Especialidade",
        queryset=Especialidade.objects.all(),
        required=False,
        empty_label="Todas",
    )
    status = forms.ChoiceField(label="Situação", choices=STATUS_CHOICES, required=False)
