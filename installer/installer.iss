[Setup]
AppName=Кот-паркурщик
AppVersion=1.0.0
AppPublisher=CatParkour Team
DefaultDirName={autopf}\CatParkour
DefaultGroupName=Кот-паркурщик
UninstallDisplayIcon={app}\CatParkour.exe
Compression=lzma2
SolidCompression=yes
OutputDir=Output
OutputBaseFilename=CatParkour_Setup_v1.0.0
WizardStyle=modern

[Languages]
Name: "russian"; MessagesFile: "compiler:Languages\Russian.isl"

[Tasks]
Name: "desktopicon"; Description: "Создать ярлык на Рабочем столе"; GroupDescription: "Дополнительные значки:"

[Files]
Source: "..\dist\CatParkour.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Кот-паркурщик"; Filename: "{app}\CatParkour.exe"
Name: "{autodesktop}\Кот-паркурщик"; Filename: "{app}\CatParkour.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\CatParkour.exe"; Description: "Запустить игру Кот-паркурщик"; Flags: nowait postinstall skipifsilent
