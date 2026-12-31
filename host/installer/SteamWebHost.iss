#define AppName "Steam Web Host"
#define AppVersion "0.2.1"
#define AppExe "SteamWebHost.exe"

[Setup]
AppId={{9DDECE82-DB8F-4D58-932A-A7E687E71CD0}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=Steam Web project
AppPublisherURL=https://github.com/lyonzheng/Steam-web
DefaultDirName={localappdata}\Programs\SteamWebHost
DefaultGroupName={#AppName}
UninstallDisplayIcon={app}\{#AppExe}
OutputDir=..\..\dist
OutputBaseFilename=SteamWebHost-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
CloseApplications=yes
RestartApplications=no
UsePreviousTasks=no

[Tasks]
Name: "desktop"; Description: "Create a desktop shortcut"; Flags: unchecked
Name: "startup"; Description: "Open the visible host app when I sign in to Windows"; GroupDescription: "Optional, only with device-owner permission:"; Flags: unchecked

[Files]
Source: "..\..\dist\{#AppExe}"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\..\dist\cloud-config.json"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\{#AppName}"; Filename: "{app}\{#AppExe}"; WorkingDir: "{app}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; WorkingDir: "{app}"; Tasks: desktop
Name: "{userstartup}\{#AppName}"; Filename: "{app}\{#AppExe}"; WorkingDir: "{app}"; Tasks: startup

[InstallDelete]
Type: files; Name: "{userstartup}\{#AppName}.lnk"; Tasks: not startup
Type: files; Name: "{autodesktop}\{#AppName}.lnk"; Tasks: not desktop

[Run]
Filename: "{app}\{#AppExe}"; Description: "Open Steam Web Host"; Flags: nowait postinstall skipifsilent unchecked
