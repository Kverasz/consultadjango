from django.db import migrations

ESPECIALIDADES = [
    ("Cardiologia", "Coração e sistema circulatório"),
    ("Clínica Geral", "Atendimento inicial e acompanhamento geral"),
    ("Dermatologia", "Pele, cabelos e unhas"),
    ("Endocrinologia", "Hormônios, diabetes e tireoide"),
    ("Geriatria", "Saúde da pessoa idosa"),
    ("Neurologia", "Cérebro e sistema nervoso"),
    ("Oftalmologia", "Olhos e visão"),
    ("Ortopedia", "Ossos, músculos e articulações"),
]


def criar_especialidades(apps, schema_editor):
    Especialidade = apps.get_model("profissionais", "Especialidade")
    for nome, descricao in ESPECIALIDADES:
        Especialidade.objects.get_or_create(nome=nome, defaults={"descricao": descricao})


def remover_especialidades(apps, schema_editor):
    Especialidade = apps.get_model("profissionais", "Especialidade")
    Especialidade.objects.filter(
        nome__in=[nome for nome, _ in ESPECIALIDADES], profissionais__isnull=True
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("profissionais", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(criar_especialidades, remover_especialidades),
    ]
