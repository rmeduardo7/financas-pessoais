def registrar(valor, categoria, descriçao, data_hora):
    return {
        "Valor": valor,
        "Categoria": categoria,
        "Descrição": descriçao,
        "DataHora": data_hora
    }

from datetime import datetime
receitas = []
despesas = []
while True:
    print("1 - Registrar finança")
    print("2 - Ver extrato")
    print("3 - Relatório")
    print("4 - Exportar")
    print("5 - Sair")
    menu = int(input(": "))
    print("=" * 30)
    match menu:
        case 1:
            tipoFinança = int(input("1 - Receita/2 - Despesa: "))
            if tipoFinança == 1:
                tipo = "Receita"
                valor = int(input("Valor: "))
                print("1 - Salario")
                print("2 - Investimentos")
                print("3 - Vendas")
                print("4 - Presentes")
                print("5 - Renda extra")
                print("6 - Outros")
                categoria = int(input("Categoria: "))
                match categoria:
                    case 1:
                        categoria = "Salario"
                    case 2:
                        categoria = "Investimentos"
                    case 3:
                        categoria = "Vendas"
                    case 4:
                        categoria = "Presentes"
                    case 5:
                        categoria = "Renda extra"
                    case 6:
                        categoria = "Outros"
                descriçao = input("Descrição: ")
                data_hora = datetime.now()
                finança = registrar(valor, categoria, descriçao, data_hora)
                receitas.append(finança)
            else:
                tipo = "Despesa"
                valor = int(input("Valor: "))
                print("1 - Alimentação")
                print("2 - Moradia")
                print("3 - Transporte")
                print("4 - Contas")
                print("5 - Lazer")
                print("6 - Outros")
                categoria = int(input("Categoria: "))
                match categoria:
                    case 1:
                        categoria = "Alimentação"
                    case 2:
                        categoria = "Moradia"
                    case 3:
                        categoria = "Transporte"
                    case 4:
                        categoria = "Contas"
                    case 5:
                        categoria = "Lazer"
                    case 6:
                        categoria = "Outros"
                descriçao = input("Descrição: ")
                data_hora = datetime.now()
                finança = registrar(valor, categoria, descriçao, data_hora)
                despesas.append(finança)
        case 2:
            if len(despesas) == 0 and len(receitas) == 0:
                print("Você não registrou nenhuma transação")
                continue
            else:
                totalReceitas = 0
                for receita in receitas:
                    totalReceitas += receita["Valor"]

                totalDespesas = 0
                for despesa in despesas:
                    totalDespesas += despesa["Valor"]

                saldo = totalReceitas - totalDespesas
                print("=" * 30)
                print(f"Saldo: {saldo}")
                print("=" * 30)

                print("=====Extrato=====")
                print("+++++Receitas+++++")
                if len(receitas) == 0:
                    print("Você não tem nenhuma receita")
                for receita in receitas:
                    print(f"Valor: {receita["Valor"]}")
                    print(f"Categoria: {receita["Categoria"]}")
                    print(f"Descrição: {receita["Descrição"]}")
                    print(f"Data e hora: {receita["DataHora"]}")
                    print("=" * 30)
                print("-----Despesas-----")
                if len(despesas) == 0:
                    print("Você não tem nenhuma despesa")
                for despesa in despesas:
                    print(f"Valor: {despesa["Valor"]}")
                    print(f"Categoria: {despesa["Categoria"]}")
                    print(f"Descrição: {despesa["Descrição"]}")
                    print(f"Data e hora: {despesa["DataHora"]}")
                    print("=" * 30)
        case 3:
            totalReceitas = 0
            for receita in receitas:
                totalReceitas += receita["Valor"]

            totalDespesas = 0
            for despesa in despesas:
                totalDespesas += despesa["Valor"]
            for despesa in despesas:
                categoria = despesa["Categoria"]
                valor = despesa["Valor"]


            saldo = totalReceitas - totalDespesas
            print("=" * 30)
            print(f"Saldo: {saldo}")
            print("Total de receitas: ", totalReceitas)
            print("Total de despesas: ", totalDespesas)
            print("\nReceitas por categoria:")
            salario = 0
            investimentos = 0
            vendas = 0
            presentes = 0
            rendaExtra = 0
            outros = 0

            for receita in receitas:
                if receita["Categoria"] == "Salario":
                    salario += receita["Valor"]

                elif receita["Categoria"] == "Investimentos":
                    investimentos += receita["Valor"]

                elif receita["Categoria"] == "Vendas":
                    vendas += receita["Valor"]

                elif receita["Categoria"] == "Presentes":
                    presentes += receita["Valor"]

                elif receita["Categoria"] == "Renda extra":
                    rendaExtra += receita["Valor"]

                elif receita["Categoria"] == "Outros":
                    outros += receita["Valor"]

            print(f"Salario: {salario}")
            print(f"Investimentos: {investimentos}")
            print(f"Vendas: {vendas}")
            print(f"Presentes: {presentes}")
            print(f"Renda extra: {rendaExtra}")
            print(f"Outros: {outros}")

            print("\nDespesas por categoria: ")
            alimentaçao = 0
            moradia = 0
            transporte = 0
            contas = 0
            lazer = 0
            outros = 0

            for despesa in despesas:
                if despesa["Categoria"] == "Alimentação":
                    alimentaçao += despesa["Valor"]

                elif despesa["Categoria"] == "Moradia":
                    moradia += despesa["Valor"]

                elif despesa["Categoria"] == "Transporte":
                    transporte += despesa["Valor"]

                elif despesa["Categoria"] == "Contas":
                    contas += despesa["Valor"]

                elif despesa["Categoria"] == "Lazer":
                    lazer += despesa["Valor"]

                elif despesa["Categoria"] == "Outros":
                    outros += despesa["Valor"]

            print(f"Alimentação: {alimentaçao}")
            print(f"Moradia: {moradia}")
            print(f"Transporte: {transporte}")
            print(f"Contas: {contas}")
            print(f"Lazer: {lazer}")
            print(f"Outros: {outros}")

            print("=" * 30)

        case 4:
            totalReceitas = 0
            for receita in receitas:
                totalReceitas += receita["Valor"]

            totalDespesas = 0
            for despesa in despesas:
                totalDespesas += despesa["Valor"]
            for despesa in despesas:
                categoria = despesa["Categoria"]
                valor = despesa["Valor"]


            saldo = totalReceitas - totalDespesas
            print("=" * 30)
            print(f"Saldo: {saldo}")
            print("Total de receitas: ", totalReceitas)
            print("Total de despesas: ", totalDespesas)
            print("\nReceitas por categoria:")
            salario = 0
            investimentos = 0
            vendas = 0
            presentes = 0
            rendaExtra = 0
            outros = 0

            for receita in receitas:
                if receita["Categoria"] == "Salario":
                    salario += receita["Valor"]

                elif receita["Categoria"] == "Investimentos":
                    investimentos += receita["Valor"]

                elif receita["Categoria"] == "Vendas":
                    vendas += receita["Valor"]

                elif receita["Categoria"] == "Presentes":
                    presentes += receita["Valor"]

                elif receita["Categoria"] == "Renda extra":
                    rendaExtra += receita["Valor"]

                elif receita["Categoria"] == "Outros":
                    outros += receita["Valor"]

            alimentaçao = 0
            moradia = 0
            transporte = 0
            contas = 0
            lazer = 0
            outros = 0

            for despesa in despesas:
                if despesa["Categoria"] == "Alimentação":
                    alimentaçao += despesa["Valor"]

                elif despesa["Categoria"] == "Moradia":
                    moradia += despesa["Valor"]

                elif despesa["Categoria"] == "Transporte":
                    transporte += despesa["Valor"]

                elif despesa["Categoria"] == "Contas":
                    contas += despesa["Valor"]

                elif despesa["Categoria"] == "Lazer":
                    lazer += despesa["Valor"]

                elif despesa["Categoria"] == "Outros":
                    outros += despesa["Valor"]

            with open("relatorio.txt", "w", encoding= "utf-8") as arquivo:
                arquivo.write("=====Relatorio=====\n")
                arquivo.write(f"Saldo: {saldo}\n")
                arquivo.write(f"Total de receitas: {totalReceitas}")
                arquivo.write(f"Total de despesas: {totalDespesas}")
                arquivo.write("\nReceitas por categoria: ")
                arquivo.write(f"Salario: {salario}")
                arquivo.write(f"Investimentos: {investimentos}")
                arquivo.write(f"Vendas: {vendas}")
                arquivo.write(f"Presentes: {presentes}")
                arquivo.write(f"Renda extra: {rendaExtra}")
                arquivo.write(f"Outros: {outros}")
                arquivo.write("\nDespesas por categoria: ")
                arquivo.write(f"Alimentação: {alimentaçao}")
                arquivo.write(f"Moradia: {moradia}")
                arquivo.write(f"Transporte: {transporte}")
                arquivo.write(f"Contas: {contas}")
                arquivo.write(f"Lazer: {lazer}")
                arquivo.write(f"Outros: {outros}")
        case 5:
            print("finalizando programa...")
            break