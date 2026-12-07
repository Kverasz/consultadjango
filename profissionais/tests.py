from django.test import TestCase
from django.urls import reverse

from .models import Especialidade, Profissional


class GestaoProfissionaisTests(TestCase):
    def setUp(self):
        # As especialidades iniciais são criadas pela migration 0002
        self.geriatria = Especialidade.objects.get(nome="Geriatria")
        self.cardiologia = Especialidade.objects.get(nome="Cardiologia")
        self.url_lista = reverse("profissionais:lista")

    def dados_validos(self, **extra):
        dados = {
            "nome": "Ana Beatriz Souza",
            "registro": "crm-pe 21345",
            "especialidade": self.geriatria.pk,
            "email": "Ana.Souza@ConsultaFacil.com.br",
            "telefone": "(81) 98811-2233",
            "ativo": "on",
        }
        dados.update(extra)
        return dados

    def test_especialidades_iniciais_criadas(self):
        self.assertEqual(Especialidade.objects.count(), 8)

    def test_tela_abre_pela_navegacao(self):
        resposta = self.client.get(reverse("core:inicio"))
        self.assertContains(resposta, self.url_lista)
        resposta = self.client.get(self.url_lista)
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Gestão de Profissionais")

    def test_cadastro_salva_no_banco_e_padroniza_campos(self):
        resposta = self.client.post(self.url_lista, self.dados_validos(), follow=True)
        self.assertEqual(Profissional.objects.count(), 1)
        p = Profissional.objects.get()
        self.assertEqual(p.registro, "CRM-PE 21345")
        self.assertEqual(p.email, "ana.souza@consultafacil.com.br")
        self.assertContains(resposta, "cadastrado com sucesso")
        self.assertContains(resposta, "Ana Beatriz Souza")

    def test_cadastro_invalido_nao_salva(self):
        resposta = self.client.post(
            self.url_lista, self.dados_validos(telefone="123", email="invalido")
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(Profissional.objects.count(), 0)
        self.assertContains(resposta, "Informe o telefone com DDD")

    def test_crm_duplicado_e_recusado(self):
        self.client.post(self.url_lista, self.dados_validos())
        self.client.post(
            self.url_lista,
            self.dados_validos(nome="Outra Pessoa", email="outra@teste.com", registro="CRM-PE 21345"),
        )
        self.assertEqual(Profissional.objects.count(), 1)

    def test_filtros_consultam_o_banco(self):
        Profissional.objects.create(
            nome="Carlos Lima", registro="CRM-PE 1", especialidade=self.cardiologia,
            email="carlos@teste.com", telefone="(81) 99999-0001", ativo=True,
        )
        Profissional.objects.create(
            nome="Mariana Cavalcanti", registro="CRM-PE 2", especialidade=self.geriatria,
            email="mariana@teste.com", telefone="(81) 99999-0002", ativo=False,
        )
        resposta = self.client.get(self.url_lista, {"especialidade": self.geriatria.pk})
        self.assertEqual(list(resposta.context["profissionais"]), [Profissional.objects.get(registro="CRM-PE 2")])

        resposta = self.client.get(self.url_lista, {"status": "ativos"})
        self.assertEqual([p.nome for p in resposta.context["profissionais"]], ["Carlos Lima"])

        resposta = self.client.get(self.url_lista, {"busca": "mari"})
        self.assertEqual([p.nome for p in resposta.context["profissionais"]], ["Mariana Cavalcanti"])

        self.assertEqual(resposta.context["totais"], {"total": 2, "ativos": 1, "inativos": 1})

    def test_editar_alternar_status_e_excluir(self):
        p = Profissional.objects.create(
            nome="Paulo Rocha", registro="CRM-PE 3", especialidade=self.cardiologia,
            email="paulo@teste.com", telefone="(81) 99999-0003",
        )
        self.client.post(
            reverse("profissionais:editar", args=[p.pk]),
            self.dados_validos(nome="Paulo Sérgio Rocha", registro="CRM-PE 3", email="paulo@teste.com"),
        )
        p.refresh_from_db()
        self.assertEqual(p.nome, "Paulo Sérgio Rocha")
        self.assertEqual(p.especialidade, self.geriatria)

        self.client.post(reverse("profissionais:alternar_status", args=[p.pk]))
        p.refresh_from_db()
        self.assertFalse(p.ativo)

        self.client.post(reverse("profissionais:excluir", args=[p.pk]))
        self.assertFalse(Profissional.objects.filter(pk=p.pk).exists())

    def test_acoes_de_alteracao_exigem_post(self):
        p = Profissional.objects.create(
            nome="Teste", registro="CRM-PE 4", especialidade=self.cardiologia,
            email="teste@teste.com", telefone="(81) 99999-0004",
        )
        self.assertEqual(self.client.get(reverse("profissionais:excluir", args=[p.pk])).status_code, 405)
        self.assertEqual(self.client.get(reverse("profissionais:alternar_status", args=[p.pk])).status_code, 405)

    def test_redirecionamento_externo_e_bloqueado(self):
        p = Profissional.objects.create(
            nome="Teste", registro="CRM-PE 5", especialidade=self.cardiologia,
            email="teste5@teste.com", telefone="(81) 99999-0005",
        )
        resposta = self.client.post(
            reverse("profissionais:alternar_status", args=[p.pk]),
            {"next": "https://site-externo.com/"},
        )
        self.assertRedirects(resposta, self.url_lista)
