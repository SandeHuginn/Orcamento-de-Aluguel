import csv
import os

class Orcamento:
    def __init__(self, cliente, tipo, quartos, vagas, criancas, parcelas):
        self.cliente = cliente
        self.tipo = tipo
        self.quartos = quartos
        self.vagas = vagas
        self.criancas = criancas
        self.parcelas = parcelas
        self.valor_base = 0
        self.valor_mensal = 0
        self.valor_contrato = 2000
        self.calcular_valor()

    def calcular_valor(self):
        if self.tipo == "Apartamento":
            self.valor_base = 700
            if self.quartos == 2:
                self.valor_base += 200
            if self.vagas >= 1:
                self.valor_base += 300
            if not self.criancas:
                self.valor_base *= 0.95

        elif self.tipo == "Casa":
            self.valor_base = 900
            if self.quartos == 2:
                self.valor_base += 250
            if self.vagas >= 1:
                self.valor_base += 300

        elif self.tipo == "Estúdio":
            self.valor_base = 1200
            if self.vagas == 2:
                self.valor_base += 250
            elif self.vagas > 2:
                self.valor_base += 250 + (self.vagas - 2) * 60

        self.valor_mensal = self.valor_base

    def resumo(self):
        return (f"\n---- RESUMO DO ORÇAMENTO ----\n"
                f"Cliente: {self.cliente}\n"
                f"Tipo: {self.tipo}\n"
                f"Quartos: {self.quartos}\n"
                f"Vagas: {self.vagas}\n"
                f"Crianças: {'Sim' if self.criancas else 'Não'}\n"
                f"Aluguel mensal: R$ {self.valor_mensal:.2f}\n"
                f"Contrato total: R$ {self.valor_contrato:.2f} "
                f"(parcelado em {self.parcelas}x de R$ {self.valor_contrato/self.parcelas:.2f})\n"
                f"Total mensal (aluguel + parcela contrato): R$ {(self.valor_mensal + self.valor_contrato/self.parcelas):.2f}\n")
    
    def gerar_csv(self, nome_arquivo):
        with open(nome_arquivo, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Parcela", "Valor Mensal (Aluguel + Contrato)"])
            valor_total_mensal = self.valor_mensal + (self.valor_contrato / self.parcelas)
            for i in range(1, 13):
                writer.writerow([i, f"R$ {valor_total_mensal:.2f}"])
        print(f"\nRelatório CSV gerado com sucesso: {nome_arquivo}")

class AplicacaoImobiliaria:
    def __init__(self):
        self.contratos = []

    def menu(self):
        while True:
            print("\n===== MENU PRINCIPAL =====")
            print("1 - Adicionar novo contrato")
            print("2 - Ver contratos existentes")
            print("3 - Ver relatórios gerados")
            print("4 - Ajuda (Como usar o aplicativo)")
            print("5 - Sair")

            opcao = input("Escolha uma opção: ")

            if opcao == "1":
                self.adicionar_contrato()
            elif opcao == "2":
                self.ver_contratos()
            elif opcao == "3":
                self.ver_relatorios()
            elif opcao == "4":
                self.ajuda()
            elif opcao == "5":
                print("Saindo do aplicativo...")
                break
            else:
                print("Opção inválida, tente novamente.")

    def adicionar_contrato(self):
        print("\n=== Adicionando novo contrato ===")
        cliente = input("Nome do cliente: ")

        tipo = ""
        while tipo not in ["1", "2", "3"]:
            print("\nTipo de imóvel:")
            print("1 - Apartamento")
            print("2 - Casa")
            print("3 - Estúdio")
            tipo = input("Escolha uma opção: ")

        if tipo == "1":
            tipo = "Apartamento"
            quartos = self.escolher_quartos(max_quartos=2)
            vagas = self.escolher_vagas(max_vagas=1)

        elif tipo == "2":
            tipo = "Casa"
            quartos = self.escolher_quartos(max_quartos=2)
            vagas = self.escolher_vagas(max_vagas=1)

        else:
            tipo = "Estúdio"
            quartos = 1
            vagas = self.escolher_vagas(max_vagas=None)  # ilimitadas

        criancas = input("Possui crianças? (s/n): ").lower() == "s"

        parcelas = 0
        while parcelas not in [1, 2, 3, 4, 5]:
            try:
                parcelas = int(input("Quantidade de parcelas do contrato (1 a 5): "))
            except ValueError:
                print("Por favor, digite um número válido.")

        orcamento = Orcamento(cliente, tipo, quartos, vagas, criancas, parcelas)
        print(orcamento.resumo())
        self.contratos.append(orcamento)

        gerar_csv = input("Deseja gerar um relatório CSV? (s/n): ").lower() == "s"
        if gerar_csv:
            nome_csv = input("Digite o nome do arquivo CSV (sem extensão): ") + ".csv"
            orcamento.gerar_csv(nome_csv)

        self.pos_acao()

    def escolher_quartos(self, max_quartos):
        while True:
            try:
                quartos = int(input("Número de quartos (1 ou 2): "))
                if quartos < 1:
                    print("O mínimo é 1 quarto. Tente novamente.")
                elif quartos > max_quartos:
                    print(f"O máximo para este imóvel é {max_quartos} quartos.")
                else:
                    return quartos
            except ValueError:
                print("Digite um número válido.")

    def escolher_vagas(self, max_vagas):
        while True:
            try:
                vagas = int(input("Número de vagas de garagem: "))
                if vagas < 0:
                    print("O número de vagas não pode ser negativo.")
                elif max_vagas and vagas > max_vagas:
                    print(f"Este tipo de imóvel permite no máximo {max_vagas} vaga(s).")
                else:
                    return vagas
            except ValueError:
                print("Digite um número válido.")

    def ver_contratos(self):
        print("\n=== Contratos Existentes ===")
        if not self.contratos:
            print("Nenhum contrato cadastrado.")
        else:
            for i, contrato in enumerate(self.contratos, 1):
                print(f"\n[{i}] {contrato.cliente} - {contrato.tipo}")
                print(contrato.resumo())
        self.retornar_menu()

    def ver_relatorios(self):
        print("\n=== Relatórios Gerados ===")
        arquivos = [f for f in os.listdir() if f.endswith(".csv")]
        if arquivos:
            for f in arquivos:
                print(f"- {f}")
        else:
            print("Nenhum relatório CSV encontrado.")
        self.retornar_menu()

    def ajuda(self):
        print("\n=== Ajuda ===")
        print("1. Escolha 'Adicionar novo contrato' para registrar um orçamento.")
        print("2. Informe o tipo de imóvel, número de quartos e vagas.")
        print("3. Informe se o cliente possui crianças e escolha a forma de parcelamento.")
        print("4. Ao final, decida se deseja gerar um relatório CSV.")
        print("5. Use 'Ver contratos existentes' para visualizar os orçamentos feitos.")
        print("6. Use 'Ver relatórios gerados' para listar os arquivos CSV disponíveis.")
        self.retornar_menu()

    def pos_acao(self):
        print("\nO que deseja fazer agora?")
        print("1 - Voltar ao menu")
        print("2 - Fazer novo contrato")
        print("3 - Sair do programa")
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            return
        elif escolha == "2":
            self.adicionar_contrato()
        elif escolha == "3":
            print("Encerrando o programa...")
            exit()
        else:
            print("Opção inválida, retornando ao menu.")

    def retornar_menu(self):
        print("\n1 - Voltar ao menu")
        print("2 - Sair do programa")
        escolha = input("Escolha: ")
        if escolha == "2":
            print("Encerrando o programa...")
            exit()


if __name__ == "__main__":
    app = AplicacaoImobiliaria()
    app.menu()