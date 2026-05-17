#define MyAppName "Flux Assist"
#define MyAppVersion "0.1"
#define MyAppPublisher "Garv-Tech"
#define MyAppExeName "FluxAssist.exe"

[Setup]

AppId={{FLUX-ASSIST}}

AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}

DefaultDirName={autopf}\Flux Assist
DefaultGroupName=Flux Assist

OutputDir=installer_output
OutputBaseFilename=FluxAssistSetup

Compression=lzma2
SolidCompression=yes

WizardStyle=modern

SetupIconFile=assets\branding\icon.ico

UninstallDisplayIcon={app}\{#MyAppExeName}

ArchitecturesInstallIn64BitMode=x64compatible

PrivilegesRequired=admin

DisableProgramGroupPage=yes

SetupLogging=yes


[Languages]

Name: "english"; MessagesFile: "compiler:Default.isl"


[Tasks]

Name: "desktopicon"; \
Description: "Create Desktop Shortcut"; \
GroupDescription: "Additional Shortcuts:"

Name: "addtopath"; \
Description: "Add Flux Assist to Windows PATH"; \
GroupDescription: "Advanced Options:"


[Files]

Source: "dist\Flux Assist\*"; \
DestDir: "{app}"; \
Flags: ignoreversion recursesubdirs createallsubdirs


[Icons]

Name: "{group}\Flux Assist"; \
Filename: "{app}\{#MyAppExeName}"; \
IconFilename: "{app}\{#MyAppExeName}"

Name: "{autodesktop}\Flux Assist"; \
Filename: "{app}\{#MyAppExeName}"; \
IconFilename: "{app}\{#MyAppExeName}"; \
Tasks: desktopicon


[Registry]

Root: HKCU; \
Subkey: "Environment"; \
ValueType: expandsz; \
ValueName: "Path"; \
ValueData: "{olddata};{app}"; \
Tasks: addtopath; \
Check: NeedsAddPath(ExpandConstant('{app}'))


[Run]

Filename: "{app}\{#MyAppExeName}"; \
Description: "Launch Flux Assist"; \
Flags: nowait postinstall skipifsilent


[Code]

function NeedsAddPath(Param: string): boolean;
var
  OrigPath: string;
begin

  if not RegQueryStringValue(
    HKCU,
    'Environment',
    'Path',
    OrigPath
  ) then
  begin

    Result := True;

  end
  else
  begin

    Result := Pos(
      Uppercase(Param),
      Uppercase(OrigPath)
    ) = 0;
  end;
end;