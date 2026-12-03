# BottonMaker Studio

Aplicativo desktop (Windows) para montar, ajustar e imprimir folhas A4 de bottons com precisão milimétrica (300 DPI).

## Funcionalidades

- **Grade dinâmica em A4:** cria automaticamente a quantidade exata de círculos conforme as imagens adicionadas (com múltiplas páginas se necessário) e distribuição uniforme de margens e vãos.
- **Medidas configuráveis:** padrão pronto para bottons de **35 mm** (corte) com **25 mm** de arte central visível e borda de dobra configurável.
- **Enquadramento manual interativo:** clique em qualquer botton para arrastar a imagem, dar zoom (barra ou scroll do mouse), duplicar ou excluir.
- **Linha guia clara/escura:** alterne entre linha pontilhada clara e escura para enxergar o limite da dobra mesmo em imagens com fundo branco *(não sai na impressão)*.
- **Exclusão rápida:** botão `✕` ao passar o mouse sobre qualquer botton e opção de limpar a folha.
- **Importação em lote:** lê imagens automaticamente de `Documentos\BottonMaker\recortes` (ou da pasta local `recortes/`).
- **Impressão direta e PDF 300 DPI:** imprima direto na impressora ou salve em PDF pelo diálogo nativo *"Salvar como..."*.
- **100% offline e janela própria:** roda via WebView2 (`pywebview`), sem navegador externo e sem portas de rede.

## Estrutura do Projeto

```text
BottonMaker/
├── app_desktop.py              # Aplicativo desktop nativo (pywebview)
├── editor_bottons.html         # Interface do editor e gerador de PDF 300 DPI
├── jspdf.umd.min.js            # Biblioteca jsPDF para uso offline
├── gerar_folhas_bottons.py     # Script CLI opcional para geração direta via Python
├── BottonMaker_Installer.iss   # Script do instalador Windows (Inno Setup)
├── instalador_guia_rapido.txt  # Texto de resumo exibido no instalador
├── LEIA-ME.txt                 # Instruções rápidas instaladas junto ao app
├── build.ps1                   # Script de build do .exe e do instalador
├── requirements.txt            # Dependências Python
├── assets/                     # Ícones e imagens do instalador
└── recortes/                   # 5 imagens de exemplo
```

## Executar em modo de desenvolvimento

```powershell
pip install -r requirements.txt
python app_desktop.py
```

## Gerar o `.exe` e o Instalador (`BottonMaker_Setup.exe`)

Requisitos: Python 3 + dependências (`requirements.txt`) e [Inno Setup 6](https://jrsoftware.org/isinfo.php) (`winget install JRSoftware.InnoSetup`).

```powershell
.\build.ps1
```

Os arquivos compilados serão salvos em:
- `dist\BottonMaker.exe`
- `release\BottonMaker_Setup.exe`

## Dica de Impressão

Na janela da impressora, selecione sempre **"Tamanho Real"** ou **"Escala: 100%"** (nunca *"Ajustar à página"*) para manter as medidas exatas em milímetros no papel.
