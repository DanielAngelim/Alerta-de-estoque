import tabula
from atualizarEstoqueMin import carregarArquivoEstoqueMin, compararEstoque

caminho = r"C:\\Users\\cliente\\Downloads\\RelatorioGeralPecas.pdf"
# carregarArquivoEstoqueMin(caminho, 2)
print(compararEstoque(caminho, 2))