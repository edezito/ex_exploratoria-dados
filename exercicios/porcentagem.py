class porcentagem:
    def exercicio_01(self):
        #-25% promoção, após a promoção +40%, voltando ao preço origial, 2100. Qual o preço antes da promoção?
        preco_final = 2100

        preco_inicial = preco_final / 1.05
        print(f"O preço antes da promoção era: R${preco_inicial:.2f}")

    def exercicio_02(self):
        #+15% lucro 1/ano, 20% lucro 2/ano. Lucro inicial 80.000,000, qual o lucro no segundo ano? Aumento percentual total?
        lucro_inicial = 80000
        lucro_1_ano = lucro_inicial * 0.15
        lucro_2_ano = (lucro_inicial + lucro_1_ano) * 0.20
        print(f"O lucro no segundo ano é: R${lucro_2_ano:.2f}")

        aumento_total = ((lucro_inicial + lucro_1_ano + lucro_2_ano) - lucro_inicial) / lucro_inicial * 100
        print(f"O aumento percentual total é: {aumento_total:.2f}%")

    def exercicio_03(self):
        # solução 40%, mistura-se 200ml com outra de 60%, nova solucação de 500ml. Qual a porcentagem de componente ativo na nova solução?
        v1, c1 = 200, 0.40
        v2, c2 = 200, 0.60
        v3, c3 = 100, 0.50
        percentual_final = (v1 * c1 + v2 * c2 + v3 * c3) / (v1 + v2 + v3) * 100
        print(f"O percentual da nova solução é: {percentual_final:.2f}%")

    def exercicio_04(self):
        #-20% desconto, pagamento à vista -10% desconto, sobre o valor descontado. Valor original 1500, qual o valor final pago à vista?
        valor_original = 1500
        desconto_1 = valor_original * 0.20
        valor_com_desconto = valor_original - desconto_1
        desconto_2 = valor_com_desconto * 0.10
        valor_final = valor_com_desconto - desconto_2
        print(f"O valor final pago à vista é: R${valor_final:.2f}")

    def exercicio_05(self):
        #+25% aumento mês/1; -15% mês/2; +20% mês/3. Preço inicial 200, qual o preço da ação ao final? Qual a variação percentual total?
        preco_inicial = 200
        preco = preco_inicial * 1.25          # +25%
        preco *= 0.85                         # -15%
        preco *= 1.20                         # +20%
        preco_final = preco
        print(f"O preço da ação ao final é: R${preco_final:.2f}")

        variacao_percentual_total = (preco_final / preco_inicial - 1) * 100
        print(f"Variação percentual total: {variacao_percentual_total:.2f}%")

    def exercicio_06(self):
        #+10% aumento mês/1; +20% mês/2. Valor final 396, qual o valor orioginal?
        valor_final = 396

        valor_inicial = valor_final / (1.10 * 1.20)
        print(f"O valor original é: R${valor_inicial:.2f}")