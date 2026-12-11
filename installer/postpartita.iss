; PostPartita installer (Inno Setup 6). Built by "Crea installatore.bat":
;   ISCC /DAppVersion=x.y.z /DRoot=<project folder> installer\postpartita.iss
; Installs for the current user only (no administrator rights needed).

#ifndef AppVersion
  #define AppVersion "0.0.0"
#endif
#ifndef Root
  #define Root ".."
#endif

[Setup]
AppId={{B792C17B-E85C-48F3-8C36-E68CC1B92863}
AppName=PostPartita
AppVersion={#AppVersion}
AppVerName=PostPartita {#AppVersion}
AppPublisher=PostPartita
AppComments=Revisione gratuita delle tue partite di scacchi, con Stockfish
DefaultDirName={autopf}\PostPartita
DefaultGroupName=PostPartita
DisableProgramGroupPage=yes
DisableDirPage=yes
PrivilegesRequired=lowest
OutputDir={#Root}\dist
OutputBaseFilename=PostPartita-Setup-{#AppVersion}
SetupIconFile={#Root}\postpartita\icon.ico
UninstallDisplayIcon={app}\PostPartita.exe
UninstallDisplayName=PostPartita
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes
RestartApplications=no
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "it"; MessagesFile: "compiler:Languages\Italian.isl"

[Tasks]
Name: "desktopicon"; Description: "Crea un'icona sul Desktop"; GroupDescription: "Icone:"

[InstallDelete]
; an update replaces the whole program folder, so no old file is left behind
Type: filesandordirs; Name: "{app}\_internal"
Type: filesandordirs; Name: "{app}\stockfish"

[Files]
Source: "{#Root}\dist\PostPartita\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "{#Root}\installer\LICENZE.txt"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\PostPartita"; Filename: "{app}\PostPartita.exe"
Name: "{autodesktop}\PostPartita"; Filename: "{app}\PostPartita.exe"; Tasks: desktopicon
Name: "{autoprograms}\PostPartita - licenze"; Filename: "{app}\LICENZE.txt"

[Run]
Filename: "{app}\PostPartita.exe"; Description: "Apri PostPartita"; Flags: nowait postinstall skipifsilent
; automatic update (silent install started by the app): reopen the new version
Filename: "{app}\PostPartita.exe"; Flags: nowait; Check: WizardSilent

[Messages]
it.WelcomeLabel2=Questo programma installerà PostPartita sul tuo computer.%n%nPostPartita analizza gratis le tue partite di chess.com e Lichess con Stockfish, ti mostra gli errori, le statistiche e i puzzle presi dai tuoi sbagli.%n%nNon servono altri programmi: Stockfish è già incluso.
