# Entrega individual: tela Django integrada ao banco de dados

**Aluno:** Kennedy de Lima Veras

**Turma:** 185 ADS, Faculdade Senac Recife

**Projeto Integrador:** Consulta Fácil, agendamento de consultas médicas para pessoas idosas

## 1. Identificação da tela

**Nome da tela:** Gestão de Profissionais de Saúde (área do administrador)

**Funcionalidade:** permite ao administrador do Consulta Fácil cadastrar os profissionais de saúde que atendem pela plataforma, consultar a lista com busca e filtros, editar os dados, ativar ou desativar um profissional para agendamento e excluir cadastros. A tela também mostra indicadores do cadastro (total, ativos, inativos e especialidades atendidas) e um gráfico de profissionais por especialidade.

A tela tem relação direta com o tema do PI: o paciente só consegue agendar consulta com um profissional que esteja cadastrado e ativo, então essa tela alimenta o restante do fluxo de agendamento.

**Acesso dentro do projeto:** menu superior, opção **Profissionais**, ou pelo card **Gestão de Profissionais** na página inicial. Endereço: `/profissionais/`.

## 2. Descrição da implementação

A tela foi feita no app Django `profissionais`, seguindo a estrutura de rotas, views, templates e models.

- **Models (`models.py`):** `Especialidade` (nome e descrição) e `Profissional` (nome, CRM/registro, especialidade, e-mail, telefone, situação ativo/inativo, data de cadastro e data da última alteração). O profissional se liga à especialidade por chave estrangeira.
- **Rotas (`urls.py`):** `/profissionais/` para listar e cadastrar, `/profissionais/<id>/editar/`, `/profissionais/<id>/status/` e `/profissionais/<id>/excluir/`.
- **Views (`views.py`):** a view principal trata o cadastro (POST) e a consulta com filtros (GET). As ações de ativar/desativar e excluir aceitam somente POST, com proteção CSRF.
- **Templates:** `lista.html` (tela principal), `editar.html` (edição) e `_form.html` (campos reaproveitados no cadastro e na edição), todos estendendo o `base.html` com o menu de navegação.
- **Formulários (`forms.py`):** validam telefone com DDD, formato de e-mail, CRM e e-mail sem repetição. Quando há erro, nada é salvo e os campos com problema ficam destacados em vermelho.

**Informações armazenadas no banco (SQLite):**

- Tabela `profissionais_profissional`: nome, CRM, especialidade, e-mail, telefone, situação (ativo/inativo), data de cadastro e data de atualização de cada profissional.
- Tabela `profissionais_especialidade`: 8 especialidades cadastradas automaticamente pela migration `0002` (Cardiologia, Clínica Geral, Dermatologia, Endocrinologia, Geriatria, Neurologia, Oftalmologia e Ortopedia).

**Informações consultadas no banco:**

- Lista de profissionais com a especialidade de cada um.
- Busca por nome ou CRM e filtros por especialidade e por situação.
- Contagens feitas direto no banco para os indicadores (total, ativos, inativos) e para o gráfico por especialidade (agrupamento por especialidade).

Também incluí 9 testes automatizados (`python manage.py test`) que conferem o cadastro no banco, a validação, os filtros, a edição, a ativação/desativação e a exclusão.

## 3. Capturas de tela

**Figura 1. Página inicial com a navegação para a tela.** O menu superior e o card levam à Gestão de Profissionais.

![Página inicial](capturas/01-inicio-navegacao.png)

**Figura 2. Tela de Gestão de Profissionais com dados vindos do banco.** Indicadores, gráfico por especialidade e lista de profissionais cadastrados.

![Tela de gestão](capturas/02-tela-gestao-profissionais.png)

**Figura 3. Validação do cadastro.** E-mail e telefone inválidos são recusados e nada é gravado no banco.

![Validação](capturas/03-validacao-dados-invalidos.png)

**Figura 4. Cadastro salvo no banco.** Mensagem de sucesso, novo profissional na lista e indicadores atualizados (de 6 para 7 profissionais, Neurologia aparece no gráfico).

![Cadastro salvo](capturas/04-cadastro-salvo.png)

**Figura 5. Consulta com filtros.** Busca no banco de profissionais de Geriatria que estão ativos.

![Consulta com filtros](capturas/05-consulta-com-filtros.png)

**Figura 6. Edição de um profissional.** Dados carregados do banco, com data de cadastro e de última alteração.

![Edição](capturas/06-edicao-profissional.png)

**Figura 7. Edição salva.** José Roberto Melo passou de inativo para ativo e o telefone foi atualizado.

![Edição salva](capturas/07-edicao-salva.png)

**Figura 8. Profissional desativado.** Paulo Sérgio Rocha passou para inativo sem ser apagado do banco.

![Profissional desativado](capturas/08-profissional-desativado.png)

**Figura 9. Registros conferidos no admin do Django.** Mesmos dados da tela, lidos da tabela `profissionais_profissional`.

![Admin do Django](capturas/09-registros-no-banco-admin.png)

**Figura 10. Recursos de acessibilidade.** Letras maiores e alto contraste, pensados para o público idoso do Consulta Fácil.

![Acessibilidade](capturas/10-acessibilidade-alto-contraste.png)
