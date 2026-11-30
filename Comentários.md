
# Devolutiva formativa — Atividade 02 da SA

**Estudante:** Yasmin  
**Turma:** Rio Negrinho — Tarde  
**UC:** Programação de Aplicativos  
**Projeto:** Delivery Rápido  
**Referência da revisão:** 30/11/2026  
**Commit analisado:** `fc491bd0`

## Evolução em relação à avaliação anterior

Na avaliação anterior, o projeto apresentava uma estrutura Python com diferentes funcionalidades, mas não possuía os arquivos necessários para demonstrar a interface web.

Na atualização publicada em 26/11/2026, foi disponibilizada uma nova versão do sistema, contendo uma aplicação Flask integrada a um template HTML.

Essa atualização permite identificar um fluxo completo de seleção de produtos, gerenciamento do carrinho e confirmação de pedidos.

## Pontos positivos

- Desenvolvimento de uma aplicação web utilizando Flask.
- Integração entre Python e HTML.
- Utilização de templates Jinja.
- Apresentação de um cardápio de produtos.
- Adição e remoção de itens do carrinho.
- Cálculo automático do subtotal.
- Aplicação da taxa de entrega.
- Cálculo do valor total do pedido.
- Formulário para preenchimento do endereço.
- Geração de comprovante após a confirmação.
- Utilização dos métodos GET e POST.
- Organização visual utilizando CSS.
- Utilização de estruturas condicionais e de repetição.
- Validação inicial do carrinho e do endereço de entrega.

## Correções e oportunidades de melhoria

### 1. Melhorar a organização do código

O arquivo `codigo/app.py` concentra o cardápio, as rotas, os cálculos e o gerenciamento dos pedidos.

Para facilitar a manutenção, procure separar as responsabilidades.

Exemplo:

    codigo/
        app.py
        regras.py
        db.py
        templates/
            index.html
        static/
            style.css
    README.md

Cada arquivo deve possuir uma finalidade específica.

Evite manter módulos antigos que não são utilizados pela aplicação atual, sem explicar sua finalidade.

### 2. Separar o CSS do HTML

As regras de estilização estão concentradas dentro da tag `<style>` do arquivo `index.html`.

O ideal é criar um arquivo `style.css` dentro da pasta `static`.

No HTML, utilize:

    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">

Essa organização facilita a manutenção e permite reutilizar o mesmo estilo em outras páginas.

### 3. Melhorar o gerenciamento do carrinho

Atualmente, o carrinho é armazenado em uma variável global:

    carrinho = []

O pedido confirmado também é mantido em uma variável global.

Isso significa que, em uma aplicação utilizada simultaneamente por diferentes usuários, os dados podem ser compartilhados indevidamente entre eles.

Para melhorar:

- Separar os carrinhos por usuário ou sessão.
- Evitar depender exclusivamente de variáveis globais.
- Armazenar os pedidos confirmados no banco de dados.

### 4. Melhorar as mensagens de validação

O sistema verifica se o carrinho está vazio e se o endereço foi preenchido.

Entretanto, quando os dados são inválidos, o usuário é redirecionado sem receber uma mensagem explicando o problema.

Procure apresentar mensagens como:

- Seu carrinho está vazio.
- Informe o endereço de entrega.
- Produto não encontrado.
- Não foi possível confirmar o pedido.

O usuário precisa compreender por que uma operação não foi realizada.

### 5. Integrar o banco de dados

A versão atual mantém os dados do carrinho e do pedido em memória.

Embora o repositório contenha um arquivo `db.py`, ele não está integrado ao fluxo da versão atual de `app.py`.

Para a próxima etapa, utilize SQLite para armazenar informações como:

- Produtos.
- Clientes.
- Pedidos.
- Itens dos pedidos.

Implemente as operações CRUD em pelo menos uma entidade.

Verifique também os arquivos SQL utilizados pelo módulo `db.py`, pois os scripts `schema.sql` e `seed.sql` referenciados nele não foram encontrados na versão analisada.

Caso esse módulo seja reaproveitado, será necessário disponibilizar os scripts ou modificar a inicialização do banco.

### 6. Melhorar a documentação do código

O código apresenta alguns comentários explicativos, mas ainda pode ser aprimorado.

Documente principalmente:

- A finalidade de cada rota.
- O funcionamento do carrinho.
- A regra da taxa de entrega.
- O cálculo do valor total.
- O processo de confirmação do pedido.
- A persistência dos registros.

Evite comentários que apenas repetem o comando escrito.

### 7. Atualizar o README

O arquivo `README.md` ainda apresenta as orientações gerais da Situação de Aprendizagem.

É necessário personalizá-lo para o projeto Delivery Rápido.

Inclua:

- Nome e objetivo do projeto.
- Autor.
- Tecnologias utilizadas.
- Requisitos de instalação.
- Instruções de execução.
- Funcionalidades disponíveis.
- Organização das pastas.
- Limitações atuais.

#### Instalação

    python -m pip install flask

#### Execução

    python codigo/app.py

No Mac:

    python3 codigo/app.py

#### Acesso pelo navegador

    http://127.0.0.1:5000

O README deve permitir que outro desenvolvedor execute o sistema sem auxílio do autor.

## Testes recomendados

| Teste | Resultado esperado |
|---|---|
| Adicionar um hambúrguer de R$ 28,50 | Total de R$ 36,50 com entrega |
| Adicionar uma pizza de R$ 45,00 | Atualizar corretamente o carrinho |
| Adicionar hambúrguer e pizza | Total de R$ 81,50 com entrega |
| Remover todos os produtos | Carrinho vazio e total zerado |
| Confirmar pedido sem endereço | Impedir confirmação |
| Confirmar pedido válido | Exibir comprovante e limpar o carrinho |
| Reiniciar após integração com SQLite | Preservar os pedidos registrados |

## Checklist para a entrega final

- [ ] Separar o CSS do HTML.
- [ ] Organizar as regras de negócio.
- [ ] Melhorar as mensagens de validação.
- [ ] Revisar o uso de variáveis globais.
- [ ] Integrar o banco de dados.
- [ ] Implementar as operações CRUD.
- [ ] Garantir a persistência das informações.
- [ ] Melhorar os comentários do código.
- [ ] Atualizar o README.
- [ ] Executar e registrar os testes.
- [ ] Publicar as alterações no GitHub.

## Mensagem final

Yasmin, a nova versão do seu projeto apresenta uma evolução importante em relação à entrega anterior.

A interface agora está integrada ao Python e possui funcionalidades coerentes com a proposta de um sistema de delivery.

Para a entrega final, concentre-se na organização do código, na persistência dos pedidos e na documentação.

É importante que você consiga explicar como os formulários HTML enviam informações ao Flask, como o Python processa essas informações e como o banco de dados deverá armazená-las.

Continue evoluindo o projeto e procure testar cada funcionalidade antes da entrega.

---
