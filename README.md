# Visão Geral do Projeto

O objetivo deste projeto é desenvolver  um sistema simples em linha de comando (CLI) para gerenciar o cadastro, leitura, atualização e exclusão (CRUD) de [itens]. O sistema deve permitir que o usuário mantenha um controle atualizado do seu catálogo de forma interativa e intuitiva.

# Estrutura de dados (O que vamos guardar)

Cada [item] gerenciado pelo sistema deve conter obrigatoriamente as seguintes informações:

- Nome: Texto que identifica o item.
- Valor: Um número (inteiro ou decimal) que representa o preço unitário do produto.

# Requisitos Funcionais (O que o sistema FAZ)

São as ações que o usuário pode executar dentro do programa.

- RF01 - Cadastrar: O sistema deve permitir a inserção de um novo [item] informando seu nome e valor númerico.

- RF02 - Listar: O sistema deve exibir todos os [itens] cadastrados, mostrando seu ID (posição na lista), nome e valor.

- RF03 - Editar: O sistema deve permitir que o usuário altere o valor númerico de um [item] escpecífico através do seu ID.

- RF04 - Excluir: O sistema deve permitir a remoção definitiva de um [item] através do seu ID.

- RF05 - Menu Interativo: O sistema deve exibir um menu de opções e rodar continuamente até que o usuário escolha a opção "Sair".

# Requisitos Não Funcionais (Como o sistema É)

- RNF01 - Interface: A interação com o usuário será inteiramente via Terminal (linha de comando).

- RNF02 - Armazenamento: Os dados serão salvos temporariamente na memória RAM usando Listas e Dicionários do Python (não haverá banco de dados nesta versão).

# Regras de Negócio (Restrições)

Condições que o código PRECISA respeitar para não quebrar ou gerar dados inválidos.

- RN01: Ao tentar editar ou excluir um [item], o sistema deve verificar se o ID digitado realmente existe na lista. Se não existir, deve exibir uma mensagem de erro ("Item não encontrado").

- RN02: Todo novo [item] cadastrado deve entrar no sistema com o Status padrão como "Verdadeira" (Ex: Ativo)