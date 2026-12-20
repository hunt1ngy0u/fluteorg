; Inno Setup script (Windows installer). NOT yet built or tested: needs a Windows machine.
; Build the bundle first:  invoke desktop-build   ->  dist\fluteorg\
#define AppName "fluteorg"
#define AppVersion "0.1.0"

[Setup]
AppId={{B7A2C1E4-5F3D-4E8A-9C6B-2D1F0A7E9B31}
AppName={#AppName}
AppVersion={#AppVersion}
DefaultDirName={autopf}\{#AppName}
DefaultGroupName={#AppName}
OutputBaseFilename=fluteorg-setup-{#AppVersion}
SetupIconFile=icons\fluteorg.ico
UninstallDisplayIcon={app}\fluteorg.exe
Compression=lzma2
SolidCompression=yes
PrivilegesRequired=lowest

[Files]
Source: "..\dist\fluteorg\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{group}\{#AppName}"; Filename: "{app}\fluteorg.exe"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\fluteorg.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Desktop shortcut"; Flags: unchecked

[Run]
Filename: "{app}\fluteorg.exe"; Description: "Open {#AppName}"; Flags: nowait postinstall skipifsilent

; Uninstall removes the program only. User data in %APPDATA%\Fluteorg stays (F-INS-08).
