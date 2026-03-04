import math


class exercicios_media_moda_mediana:

    def exercicio_01(self):
        notas = []

        n = 0

        while (n !=  10):
            nota = float(input("Digite sua nota: "))
            notas.append(nota)
            n+=1

        media = sum(notas) / len(notas)
        print(f"A média das notas é: {media}")

        moda = max(set(notas), key=notas.count)
        print(f"A moda das notas é: {moda}")

        mediana = sorted(notas)[len(notas) // 2]
        print(f"A mediana das notas é: {mediana}")

    def exercicio_02(self):

        notas = []

        nota1 = float(input("Digite sua Conhecimentos Gerais: "))
        nota2 = float(input("Digite sua Matemática: "))
        nota3 = float(input("Digite sua Língfua Portuguesa: "))
        notas.extend([nota1, nota2, nota3])


        media_ponderada = (notas[0] + notas[1]*2 + notas[2]*3) / 6

        if media_ponderada >= 6:    
            print(f"Parabéns, você foi aprovado com média {media_ponderada:.2f}!")

        else:
            print(f"Infelizmente, você foi reprovado com média {media_ponderada:.2f}.")

class exercicios_desvio_padrao:
    def exercicio_01(self):

        numeros = []

        n = 0

        while (n != 3):
            numero = float(input("Digite a pontuação da prova: "))
            numeros.append(numero)
            n+=1

        media = sum(numeros) / len(numeros)

        variancia = sum((x - media) ** 2 for x in numeros) / len(numeros)

        desvio_padrao = math.sqrt(variancia)

        print(f"O desvio padrão dos números é: {desvio_padrao:.2f}")

    def exercicio_02(self):

        atletas = {
            'Atleta 1': [],
            'Atleta 2': [],
            'Atleta 3': []
        }

        for nome in atletas:
            print(f"--- {nome} ---")
            for i in range(3):
                valor = float(input(f"Pontuação do salto {i+1}: "))
                atletas[nome].append(valor)

        medias = {nome: sum(saltos) / len(saltos) for nome, saltos in atletas.items()}

        maior_media = max(medias.values())
        campeoes = [nome for nome, m in medias.items() if m == maior_media]

        if len(campeoes) > 1:
            print(f"Empate! As maiores médias ({maior_media:.2f}) foram de: {', '.join(campeoes)}")
        else:
            print(f"O atleta com a maior média é {campeoes[0]}: {maior_media:.2f}")

        atletas_desvio = {nome: math.sqrt(sum((x - medias[nome]) ** 2 for x in saltos) / len(saltos)) for nome, saltos in atletas.items()} 
        for nome, desvio in atletas_desvio.items():
            print(f"O desvio padrão de {nome} é: {desvio:.2f}")
        atleta_regular = min(atletas_desvio, key=atletas_desvio.get)
        print(f"O atleta mais regular é {atleta_regular} com desvio padrão de {atletas_desvio[atleta_regular]:.2f}")

        