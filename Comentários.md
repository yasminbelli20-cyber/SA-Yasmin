# Devolutiva formativa — B4 da SA

**Estudante:** Yasmin  
**Turma:** Rio Negrinho — Tarde  
**Unidade Curricular:** Programação de Aplicativos  
**Projeto:** Delivery Rápido  
**Atividade:** Banco de dados e operações CRUD  
**Referência da revisão:** 02/12/2026  
**Arquivo analisado:** `codigo/app.py`

## O que você já conseguiu desenvolver

Yasmin, na devolutiva realizada em 30/11, uma das principais dificuldades identificadas era que as informações dos pedidos permaneciam apenas durante a execução da aplicação.

Embora existisse uma estrutura relacionada ao banco de dados, ela ainda não estava integrada ao fluxo principal do sistema.

Nesta nova versão, o projeto apresenta uma implementação SQLite que permite recuperar o cardápio e registrar os pedidos realizados.

Essa alteração representa uma evolução concreta em relação à entrega anterior.

Pontos positivos identificados:

- Integração do SQLite ao código Python.
- Criação do banco `delivery.db`.
- Desenvolvimento da função `inicializar_banco()`.
- Criação das tabelas `produtos`, `pedidos` e `itens_pedido`.
- Inserção automática do cardápio inicial.
- Verificação da existência de produtos antes da inicialização.
- Desenvolvimento da função `carregar_cardapio()`.
- Consulta dos produtos diretamente no banco.
- Registro dos pedidos confirmados.
- Utilização de `lastrowid` para associar os itens ao pedido.
- Utilização de consultas parametrizadas.
- Confirmação das operações por meio de commit.

## Comparação com a devolutiva anterior

### 1. Integração com o banco de dados — ATENDIDO

O cardápio e os pedidos passaram a utilizar o SQLite.

### 2. Persistência dos pedidos — ATENDIDO NO CÓDIGO

A rota `/confirmar` grava o pedido e os itens correspondentes.

Dessa forma, o pedido confirmado não depende exclusivamente das variáveis existentes durante a execução.

### 3. Implementação das operações CRUD — PARCIALMENTE ATENDIDO

Foram identificados comandos INSERT e SELECT.

Entretanto, não foram identificadas operações UPDATE e DELETE para manipular os registros persistidos.

### 4. Separação dos carrinhos por usuário — PENDENTE

A devolutiva anterior havia recomendado revisar as variáveis globais utilizadas no gerenciamento dos pedidos.

A versão atual ainda apresenta:

    carrinho = []
    pedido_confirmado = None

Essas estruturas precisam ser revisadas.

## O que precisa ser corrigido

### 5. Completar as operações CRUD

O cardápio inicial é inserido automaticamente na tabela `produtos`.

Porém, a aplicação ainda não disponibiliza funcionalidades administrativas para modificar esses registros.

É importante compreender que adicionar ou remover um item do carrinho não representa necessariamente uma operação de banco de dados.

No código atual, a remoção utiliza uma operação sobre a lista:

    carrinho.pop(indice)

Essa ação modifica a lista existente na memória.

Ela não executa um comando DELETE no SQLite.

**Como melhorar:** implementar um gerenciamento simples de produtos.

Exemplo de operações:

#### Cadastro

    INSERT INTO produtos (nome, preco)
    VALUES (?, ?);

#### Consulta

    SELECT id, nome, preco
    FROM produtos;

#### Atualização

    UPDATE produtos
    SET preco = ?
    WHERE id = ?;

#### Exclusão

    DELETE FROM produtos
    WHERE id = ?;

Depois de implementar as funções Python, conecte essas operações a formulários ou botões da interface.

### 6. Separar os carrinhos dos usuários

O carrinho permanece armazenado em uma variável global.

Isso significa que diferentes usuários conectados ao mesmo servidor podem compartilhar informações indevidamente.

Exemplo:

1. Um usuário adiciona um hambúrguer.
2. Outro usuário adiciona uma pizza.
3. Os produtos podem ser armazenados na mesma lista.

**Como melhorar:** utilizar sessões Flask para organizar os carrinhos individualmente.

Cada usuário deverá visualizar apenas os itens adicionados durante sua própria sessão.

O pedido confirmado poderá ser recuperado do banco utilizando seu identificador, com as devidas verificações de acesso.

### 7. Tratar falhas durante a confirmação dos pedidos

A confirmação envolve duas operações relacionadas:

- Inserir o pedido na tabela `pedidos`.
- Inserir os produtos na tabela `itens_pedido`.

Caso ocorra uma falha durante a inserção dos itens, o sistema precisa evitar que um pedido incompleto seja registrado.

**Como melhorar:** utilizar tratamento de exceções e rollback.

Exemplo de estrutura:

    try:
        # Inserir o pedido.
        # Inserir os itens.
        conexao.commit()

    except sqlite3.Error:
        conexao.rollback()

    finally:
        conexao.close()

Caso a operação falhe, mantenha o carrinho disponível para uma nova tentativa.

Também apresente uma mensagem explicando o motivo da falha.

### 8. Melhorar a inicialização do banco

A função `inicializar_banco()` é executada dentro da condição:

    if __name__ == "__main__":

Isso funciona quando o arquivo é executado diretamente.

Entretanto, outras formas de inicializar uma aplicação Flask podem não executar automaticamente esse trecho.

Documente o comando correto de execução e garanta que o banco seja inicializado antes das operações.

O caminho de `delivery.db` também deve ser definido de forma previsível, evitando a criação de diferentes bancos dependendo do diretório utilizado no terminal.

## Oportunidades de melhoria

### 9. Consultar pedidos já realizados

Atualmente, a confirmação grava o pedido no banco e apresenta as informações ao usuário.

Uma funcionalidade interessante seria permitir consultar pedidos anteriores.

Essa consulta pode recuperar:

- Identificador.
- Endereço.
- Data do pedido.
- Produtos selecionados.
- Subtotal.
- Taxa de entrega.
- Valor total.

Assim, a persistência implementada poderá ser demonstrada de maneira mais clara pela interface.

### 10. Melhorar a organização das funções

O arquivo principal ainda concentra rotas, consultas, cálculos e gerenciamento do carrinho.

Continue utilizando as funções existentes, mas considere separar gradualmente as operações de banco das regras de negócio.

Isso facilitará a manutenção do sistema.

## Testes recomendados

| Teste | Resultado esperado |
|---|---|
| Inicializar o banco vazio | As três tabelas são criadas |
| Reiniciar a aplicação | O cardápio inicial não é duplicado |
| Adicionar hambúrguer de R$ 28,50 | O produto aparece no carrinho |
| Adicionar refrigerante de R$ 6,50 | O subtotal passa para R$ 35,00 |
| Confirmar o pedido com taxa de R$ 8,00 | O valor total é R$ 43,00 |
| Consultar o SQLite | O pedido e os itens estão registrados |
| Reiniciar após confirmar | O pedido permanece armazenado |
| Abrir dois navegadores após implementar sessões | Os carrinhos permanecem separados |
| Alterar preço de produto | O novo valor é recuperado do banco |
| Excluir produto de teste | O registro deixa de aparecer no cardápio |
| Simular falha durante a confirmação | O pedido incompleto não é gravado |

## Prioridades para a próxima versão

- [ ] Completar as quatro operações CRUD de produtos.
- [ ] Separar os carrinhos por sessão.
- [ ] Tratar erros durante a gravação dos pedidos.
- [ ] Implementar uma consulta de pedidos anteriores.
- [ ] Padronizar a localização do banco.
- [ ] Atualizar o README.
- [ ] Demonstrar os testes na apresentação final.

## Mensagem final

Yasmin, você resolveu uma das principais pendências identificadas na devolutiva anterior: a integração do banco de dados ao fluxo de pedidos.

O projeto já permite que as informações deixem de existir apenas durante a execução da aplicação e sejam registradas permanentemente.

Agora, concentre-se em completar as operações de gerenciamento dos produtos e separar corretamente os carrinhos dos usuários.

Essas melhorias podem ser implementadas aproveitando a estrutura existente, sem a necessidade de desenvolver novamente toda a interface.

Na apresentação final, procure demonstrar a diferença entre remover um item de uma lista Python e excluir um registro do SQLite.

Essa compreensão é fundamental para consolidar os conhecimentos trabalhados nesta atividade.
