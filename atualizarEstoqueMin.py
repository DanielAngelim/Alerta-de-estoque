import tabula
import json

def getEstoqueMin():
    caminho = 'C:\\Users\\cliente\\Documents\\codigosDaniel\\AlertaDeEstoque\\estoqueMinimo.json'
    with open (caminho, 'r', encoding='utf-8') as arquivo:
        estoqueMin = json.load(arquivo)
    return estoqueMin

def atualizarEstoqueMin(listaPecas:json):
    estoqueMin = getEstoqueMin()
    for chave in listaPecas:
        estoqueMin[chave] = listaPecas[chave]
    with open ('C:\\Users\\cliente\\Documents\\codigosDaniel\\AlertaDeEstoque\\estoqueMinimo.json', 'w', encoding='utf-8') as arquivo:
        json.dump(estoqueMin, arquivo)

def carregarArquivoEstoqueMin(caminhoPDF, pagina='all'):
    lista_tabelas = tabula.read_pdf(caminhoPDF, pages=pagina)
    tabela = lista_tabelas[0]
    listaPecas = {}
    for i in range(len(tabela['Cód.Int.:'])):
        codigo = str(tabela['Cód.Int.:'][i])
        estoqueMin = int(tabela['Unnamed: 0'][i])
        listaPecas[codigo] = estoqueMin
    atualizarEstoqueMin(listaPecas)

def compararEstoque(caminhoPDF, pagina='all'):
    lista_tabelas = tabula.read_pdf(caminhoPDF, pages=pagina)
    tabela = lista_tabelas[0]
    estoqueMin = getEstoqueMin()
    listaPedido = []
    for i in range(len(tabela['Cód.Int.:'])):
        codigo = str(tabela['Cód.Int.:'][i])
        saldo = float(tabela['Saldo:'][i])
        if codigo in estoqueMin:
            peca = {"codigo":codigo, "saldo":saldo, "minimo":estoqueMin[codigo]}
            if saldo <= estoqueMin[codigo]:
                peca['situacao'] = "abaixo do minimo"
            elif (saldo * 0.75) <= estoqueMin[codigo]:
                peca['situacao'] = "proximo do minimo"           
            else:
                peca['situacao'] = "estoque bom"
            listaPedido.append(peca)
    return listaPedido