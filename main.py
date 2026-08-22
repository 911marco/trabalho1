import csv

# Classe principal
class Imovel:
    def __init__(self, tipo):
        self.tipo = tipo
        self.valor_base = 0.0

    def calcular_aluguel(self):
        pass

# Classes filhas baseadas na principal
class Apartamento(Imovel):
    def __init__(self, quartos, tem_garagem, tem_criancas):
        super().__init__("Apartamento")
        self.valor_base = 700.0
        self.quartos = quartos
        self.tem_garagem = tem_garagem
        self.tem_criancas = tem_criancas

    def calcular_aluguel(self):
        total = self.valor_base
        if self.quartos == 2:
            total = total + 200.0
        if self.tem_garagem == True:
            total = total + 300.0
        
        # se nao tem crianca ganha 5%
        if self.tem_criancas == False:
            total = total - (total * 0.05)
            
        return total

class Casa(Imovel):
    def __init__(self, quartos, tem_garagem):
        super().__init__("Casa")
        self.valor_base = 900.0
        self.quartos = quartos
        self.tem_garagem = tem_garagem

    def calcular_aluguel(self):
        total = self.valor_base
        if self.quartos == 2:
            total = total + 250.0
        if self.tem_garagem == True:
            total = total + 300.0
        return total

class Estudio(Imovel):
    def __init__(self, vagas_garagem):
        super().__init__("Estúdio")
        self.valor_base = 1200.0
        self.vagas_garagem = vagas_garagem

    def calcular_aluguel(self):
        total = self.valor_base
        if self.vagas_garagem > 0:
            if self.vagas_garagem <= 2:
                total = total + 250.0
            else:
                extra = self.vagas_garagem - 2
                total = total + 250.0 + (extra * 60.0)
        return total

# Classe do orçamento final
class Orcamento:
    def __init__(self, imovel, parcelas):
        self.imovel = imovel
        self.contrato_total = 2000.0
        
        # garantindo que nao passe de 5 vezes
        if parcelas > 5:
            self.parcelas = 5
        elif parcelas < 1:
            self.parcelas = 1
        else:
            self.parcelas = parcelas
            
        self.valor_parcela = self.contrato_total / self.parcelas
        self.aluguel = self.imovel.calcular_aluguel()

    def mostrar_resumo(self):
        print("--- RESUMO ORCAMENTO R.M ---")
        print(f"Imovel escolhido: {self.imovel.tipo}")
        print(f"Valor do aluguel: R$ {self.aluguel:.2f}")
        print(f"Contrato: R$ 2000.00 parcelado em {self.parcelas}x de R$ {self.valor_parcela:.2f}")
        print("----------------------------")

    def criar_csv(self, nome="orcamento_12_meses.csv"):
        with open(nome, mode='w', newline='', encoding='utf-8') as f:
            planilha = csv.writer(f)
            planilha.writerow(["Mes", "Valor Aluguel", "Parcela Contrato", "Total a Pagar no Mes"])

            for mes in range(1, 13):
                if mes <= self.parcelas:
                    parc = self.valor_parcela
                else:
                    parc = 0.0
                    
                total_mes = self.aluguel + parc
                planilha.writerow([mes, f"R$ {self.aluguel:.2f}", f"R$ {parc:.2f}", f"R$ {total_mes:.2f}"])

        print("Arquivo CSV gerado com sucesso.")

# Executando o programa para testar
if __name__ == "__main__":
    # Testando com um apartamento de 2 quartos com garagem e sem filho
    meu_imovel = Apartamento(2, True, False)
    meu_orcamento = Orcamento(meu_imovel, 5)
    
    meu_orcamento.mostrar_resumo()
    meu_orcamento.criar_csv()