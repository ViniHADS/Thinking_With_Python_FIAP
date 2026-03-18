## Sistema simples de recomendação de filmes baseado em idade e gênero favorito do usuário.

#   Você está desenvolvendo o motor de sugestões de uma nova plataforma de streaming. O sistema deve recomendar um filme com base em duas variáveis:
#   a idade do usuário (para garantir que ele veja algo apropriado) e o gênero favorito (Ação ou Drama).

## Regras de Negócio:
#   Classificação Etária (Filtro Principal):
#   Se o usuário tiver menos de 14 anos, ele s pode receber recomendaes de filmes da categoria "infanto-juvenil".
#   Se tiver 14 anos ou mais, o sistema deve checar o gênero preferido.
#   Lógica de Gêneros (Para Maiores de 14):
#   Se o gênero for "Ação", recomende: "Batman: O Cavaleiro das Trevas".
#   Se o gênero for "Drama", recomende: "O Lado Bom da Vida".
#   Lógica para Menores de 14:
#   Se o gênero for "Ação", recomende: "Os Incríveis".
#   Se o gênero for "Drama", recomende: "Extraordinário".
#   Tratamento de Erro:
#   Se o usuário digitar um gênero que não seja "Ação" ou "Drama", o sistema deve dizer:
#   "Gênero não disponível no catálogo".

## ================================================================================================== ##

# Entrada da idade (se não for número inteiro, vai gerar ValueError)
age = int(input('Digite sua idade: '))

## ================================================================================================== ##

# Entrada do gênero favorito (limpa espaços e coloca em minúsculas)
user_favorite_type = input('Qual o seu estilo de filme favorito? (Acao/Drama) ').strip().lower()

## ================================================================================================== ##

# Verifica se o gênero informado está no catálogo
if user_favorite_type not in ('acao', 'drama'):
    print('Gênero não disponível no catálogo. Por favor, escolha "Acao" ou "Drama".')
else:
    # Escolhe o filme com base na idade e no gênero
    if age > 14 and user_favorite_type == 'acao':
        Movie = 'Batman: The Dark Knight'
    elif age > 14 and user_favorite_type == 'drama':
        Movie = 'O Lado Bom da Vida'
    elif age <= 14 and user_favorite_type == 'acao':
        Movie = 'The Incredibles'
    else:
        Movie = 'Extraordinário'

    print(f'Com base na sua idade e gênero favorito, recomendamos o filme: {Movie}')

## ================================================================================================== ##