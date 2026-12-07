from django.core.management.base import BaseCommand

from profissionais.models import Especialidade, Profissional

# Dados fictícios, só para demonstração da tela
PROFISSIONAIS_DEMO = [
    ("Ana Beatriz Souza", "CRM-PE 21345", "Geriatria", "ana.souza@consultafacil.com.br", "(81) 98811-2233", True),
    ("Carlos Henrique Lima", "CRM-PE 18760", "Cardiologia", "carlos.lima@consultafacil.com.br", "(81) 99123-4567", True),
    ("Fernanda Albuquerque", "CRM-PE 30211", "Oftalmologia", "fernanda.alb@consultafacil.com.br", "(81) 98456-7788", True),
    ("José Roberto Melo", "CRM-PE 15002", "Clínica Geral", "jose.melo@consultafacil.com.br", "(81) 99654-1020", False),
    ("Mariana Cavalcanti", "CRM-PE 27456", "Geriatria", "mariana.cav@consultafacil.com.br", "(81) 98701-3344", True),
    ("Paulo Sérgio Rocha", "CRM-PE 22987", "Ortopedia", "paulo.rocha@consultafacil.com.br", "(81) 99211-5566", True),
]


class Command(BaseCommand):
    help = "Cadastra profissionais fictícios para demonstrar a tela de gestão."

    def handle(self, *args, **options):
        criados = 0
        for nome, registro, esp, email, telefone, ativo in PROFISSIONAIS_DEMO:
            especialidade, _ = Especialidade.objects.get_or_create(nome=esp)
            _, novo = Profissional.objects.get_or_create(
                registro=registro,
                defaults={
                    "nome": nome,
                    "especialidade": especialidade,
                    "email": email,
                    "telefone": telefone,
                    "ativo": ativo,
                },
            )
            criados += int(novo)
        self.stdout.write(
            self.style.SUCCESS(f"{criados} profissional(is) de demonstração cadastrado(s).")
        )
