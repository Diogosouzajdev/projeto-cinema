print('-' *30)
print('CINEMA NOVO' .center(30))
print('-' *30)
print('Filmes em cartaz ')
print('-' *30)

print('1 - Interestelar')
print('2 - Gente Grande')
print('3 - Toy Story')
print('4 - Invocação do Mal')
print('-' *30)
while True:
    try:
        filme = int( (input('Qual filme deseja assistir? ')))
    except ValueError:
        print('Digite apenas números ')
        continue
    if filme == 1:
        print('Filme: Interestelar'
          '\nGênero: Ficção'
          '\nDuração: 2h 49 min'
          '\nClassificação 10 anos')

    elif filme == 2:
         print('Filme: Gente Grande'
          '\nGênero: Comédia'
          '\nDuração: 1h 42 min'
          '\nClassificação: 12 anos')

    elif filme == 3:
        print('Filme: Toy Story'
          '\nGênero: Animação / Aventura'
          '\nDuração: 1h 21 min'
          '\nClassificação: Livre')

    elif filme == 4:
        print('Filme: Invocação do Mal'
          '\nGênero: Terror / Suspense'
          '\nDuração: 1h 52 min'
          '\nClassificação 14 anos')

    else:
      print('Opção invalida')
      continue
    break



