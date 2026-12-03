# BottonMaker Studio

Aplicativo para **Windows**, **Android (tablet/celular)** e **Web (PWA)** para montar, ajustar e imprimir folhas A4 de bottons com precisão milimétrica (300 DPI).

## Funcionalidades

- **Grade dinâmica em A4:** cria automaticamente a quantidade exata de círculos conforme as imagens adicionadas (com múltiplas páginas se necessário) e distribuição uniforme de margens e vãos.
- **Medidas configuráveis:** padrão pronto para bottons de **35 mm** (corte) com **25 mm** de arte central visível e borda de dobra configurável.
- **Enquadramento manual (mouse e toque):** toque ou clique em qualquer botton para mover a imagem, dar zoom (barra, scroll ou **pinça com 2 dedos no tablet**), duplicar ou excluir.
- **Linha guia clara/escura:** alterne entre linha pontilhada clara e escura para enxergar bem em fotos com fundo branco *(não sai na impressão)*.
- **Impressão direta, PDF 300 DPI e Compartilhamento:**
  - **Windows:** imprime direto na impressora ou salva em PDF via diálogo nativo *"Salvar como..."*.
  - **Android:** imprime pela rede Wi-Fi (`PrintManager` nativo), salva em `Downloads/BottonMaker/` ou compartilha o PDF no WhatsApp/Drive.
  - **PWA (GitHub Pages):** instalável direto na tela inicial do tablet/celular e funciona **100% offline**.

## Estrutura do Projeto

```text
BottonMaker/
├── app_desktop.py              # Aplicativo desktop Windows (pywebview)
├── editor_bottons.html         # Interface unificada (Windows, Android e PWA)
├── jspdf.umd.min.js            # Biblioteca jsPDF para uso offline
├── gerar_folhas_bottons.py     # Script CLI opcional em Python
├── BottonMaker_Installer.iss   # Instalador Windows (Inno Setup)
├── build.ps1                   # Build unificado (Windows + PWA + Android)
├── docs/                       # Versão PWA pronta para GitHub Pages (/docs)
│   ├── index.html
│   ├── manifest.json
│   ├── sw.js
│   └── icons/
├── android/                    # Projeto Android nativo (Gradle + WebView)
├── assets/                     # Ícones e banners
└── recortes/                   # 5 imagens de exemplo
```

## Ativar o PWA no GitHub Pages

1. No repositório do GitHub, vá em **Settings → Pages**.
2. Em **Build and deployment → Source**, selecione **Deploy from a branch**.
3. Escolha a branch **`main`** e a pasta **`/docs`**, depois clique em **Save**.
4. Abra o link gerado no Chrome do tablet e toque em **"📲 Instalar App"** (ou menu `⋮` → *"Instalar aplicativo"*).

## Executar e Compilar

### Windows (desenvolvimento)
```powershell
pip install -r requirements.txt
python app_desktop.py
```

### Gerar tudo (Windows `.exe`, Instalador, PWA e Android `.apk`)
```powershell
.\build.ps1
```

Saídas geradas:
- `dist\BottonMaker.exe`
- `release\BottonMaker_Setup.exe`
- `release\BottonMaker_Android_v1.1.0.apk`

## Dica de Impressão

Na janela da impressora, selecione sempre **"Tamanho Real"** ou **"Escala: 100%"** (nunca *"Ajustar à página"*) para manter as medidas exatas em milímetros no papel.
