[Setup]
AppId={{8F4E3A21-7C91-4B5D-9E2A-4D6B1C8F9012}
AppName=BottonMaker Studio
AppVersion=1.1
AppPublisher=BottonMaker Studio
DefaultDirName={localappdata}\BottonMaker
DisableWelcomePage=no
DisableDirPage=no
DisableProgramGroupPage=yes
DisableReadyPage=no
PrivilegesRequired=lowest
WizardStyle=modern
WizardImageFile=assets\wizard_banner.bmp
WizardSmallImageFile=assets\wizard_small.bmp
SetupIconFile=assets\app_icon.ico
UninstallDisplayIcon={app}\BottonMaker.exe
InfoBeforeFile=instalador_guia_rapido.txt
Compression=lzma2/max
SolidCompression=yes
OutputDir=release
OutputBaseFilename=BottonMaker_Setup

[Languages]
Name: "brazilianportuguese"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[Messages]
WelcomeLabel2=Este assistente vai instalar o BottonMaker Studio no seu computador.%n%nA instalação é rápida, simples e você poderá escolher a pasta e os atalhos desejados.%n%nClique em Avançar para continuar.
FinishedLabel=O BottonMaker Studio foi instalado com sucesso!%n%nDica: na hora de imprimir suas folhas de bottons, selecione sempre "Tamanho Real" ou "Escala: 100%" na impressora.

[Tasks]
Name: "desktopicon"; Description: "Criar atalho do BottonMaker na Área de Trabalho"; GroupDescription: "Atalhos:"; Flags: checkedonce
Name: "startmenuicon"; Description: "Criar atalho no Menu Iniciar"; GroupDescription: "Atalhos:"; Flags: checkedonce
Name: "sampleimages"; Description: "Incluir 5 imagens de exemplo em Documentos\BottonMaker\recortes"; GroupDescription: "Opções extras:"; Flags: checkedonce
Name: "recortesshortcut"; Description: "Criar atalho da pasta 'recortes' na Área de Trabalho"; GroupDescription: "Opções extras:"; Flags: unchecked

[Dirs]
Name: "{userdocs}\BottonMaker\recortes"

[Files]
Source: "dist\BottonMaker.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "assets\app_icon.ico"; DestDir: "{app}"; Flags: ignoreversion
Source: "LEIA-ME.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "recortes\*"; DestDir: "{userdocs}\BottonMaker\recortes"; Flags: ignoreversion onlyifdoesntexist; Tasks: sampleimages

[Icons]
Name: "{userdesktop}\BottonMaker Studio"; Filename: "{app}\BottonMaker.exe"; IconFilename: "{app}\app_icon.ico"; Tasks: desktopicon
Name: "{userprograms}\BottonMaker Studio\BottonMaker Studio"; Filename: "{app}\BottonMaker.exe"; IconFilename: "{app}\app_icon.ico"; Tasks: startmenuicon
Name: "{userprograms}\BottonMaker Studio\Desinstalar BottonMaker Studio"; Filename: "{uninstallexe}"; Tasks: startmenuicon
Name: "{userdesktop}\Pasta Recortes (Bottons)"; Filename: "{userdocs}\BottonMaker\recortes"; Tasks: recortesshortcut

[Run]
Filename: "{app}\BottonMaker.exe"; Description: "Abrir o BottonMaker Studio agora"; Flags: nowait postinstall skipifsilent
Filename: "{userdocs}\BottonMaker\recortes"; Description: "Abrir a pasta 'recortes' (Documentos\BottonMaker\recortes)"; Flags: postinstall shellexec skipifsilent unchecked
