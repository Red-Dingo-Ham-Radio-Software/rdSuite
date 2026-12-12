<#
.SYNOPSIS
  Packs a built rdSuite program into an .msix for the Microsoft Store.
.DESCRIPTION
  The Store signs the package when it is submitted, so no certificate is needed here.
  Payload is the folder the program runs from (the same files its installer installs).
  Needs makeappx.exe from the Windows SDK. It never starts the program.
.EXAMPLE
  .\build-msix.ps1 -App rdlog -Version 3.0.4 -Payload C:\build\rdlog-payload -Icon C:\build\icon.png -Out C:\Store\rdLog-3.0.4
#>
param(
  [Parameter(Mandatory)][ValidateSet('rdlog','rdskimmer','rdnexus')][string]$App,
  [Parameter(Mandatory)][string]$Version,
  [Parameter(Mandatory)][string]$Payload,
  [Parameter(Mandatory)][string]$Icon,
  [ValidateSet('x64','arm64')][string]$Arch = 'x64',
  [string]$Out = '.'
)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing

$cfg = Get-Content (Join-Path $PSScriptRoot 'apps.json') -Raw | ConvertFrom-Json
$a = $cfg.apps.$App
if (-not $a.identity -or -not $a.publisher) {
  throw "apps.json has no Store identity for $App yet: reserve the name in Partner Center and copy Package/Identity/Name and Package/Identity/Publisher (CN=...) into tools/msix/apps.json."
}
# Store package versions are four numbers and the last one must be 0.
$parts = @($Version -split '[^0-9]+' | Where-Object { $_ -ne '' } | Select-Object -First 3)
while ($parts.Count -lt 3) { $parts += '0' }
$msixVersion = ($parts -join '.') + '.0'

if (-not (Test-Path (Join-Path $Payload $a.executable))) { throw "No $($a.executable) in $Payload" }

$work = Join-Path ([IO.Path]::GetTempPath()) "rdsuite-msix-$App-$([guid]::NewGuid().ToString('N'))"
New-Item -ItemType Directory $work | Out-Null
try {
  Copy-Item (Join-Path $Payload '*') $work -Recurse
  $assets = New-Item -ItemType Directory (Join-Path $work 'Assets')
  $src = [Drawing.Image]::FromFile((Resolve-Path $Icon).Path)
  foreach ($logo in @(@('StoreLogo',50,50), @('Square44x44Logo',44,44), @('Square150x150Logo',150,150), @('Wide310x150Logo',310,150))) {
    $bmp = New-Object Drawing.Bitmap $logo[1], $logo[2]
    $g = [Drawing.Graphics]::FromImage($bmp)
    $g.InterpolationMode = 'HighQualityBicubic'
    $side = [Math]::Min($logo[1], $logo[2])
    $g.DrawImage($src, [int](($logo[1] - $side) / 2), [int](($logo[2] - $side) / 2), $side, $side)
    $bmp.Save((Join-Path $assets "$($logo[0]).png"), [Drawing.Imaging.ImageFormat]::Png)
    $g.Dispose(); $bmp.Dispose()
  }
  $src.Dispose()

  $esc = { param($s) [Security.SecurityElement]::Escape([string]$s) }
  $protocol = ''
  if ($a.protocol) {
    $protocol = "<uap:Extension Category=`"windows.protocol`"><uap:Protocol Name=`"$($a.protocol)`"><uap:DisplayName>$(& $esc $a.displayName) activation link</uap:DisplayName></uap:Protocol></uap:Extension>"
  }
  # Start at sign-in: a startup task the program switches itself (WinRT StartupTask), off until
  # the operator turns it on. Its TaskId is the one the program asks for, never a Run key, whose
  # path would name this version's install folder and break at the first Store update.
  $startup = ''
  if ($a.startupTask) {
    $startup = "<desktop:Extension Category=`"windows.startupTask`" Executable=`"$(& $esc $a.executable)`" EntryPoint=`"Windows.FullTrustApplication`"><desktop:StartupTask TaskId=`"$(& $esc $a.startupTask)`" Enabled=`"false`" DisplayName=`"$(& $esc $a.displayName)`" /></desktop:Extension>"
  }
  $manifest = (Get-Content (Join-Path $PSScriptRoot 'AppxManifest.template.xml') -Raw).
    Replace('{IDENTITY}', (& $esc $a.identity)).
    Replace('{PUBLISHER}', (& $esc $a.publisher)).
    Replace('{VERSION}', $msixVersion).
    Replace('{ARCH}', $Arch).
    Replace('{DISPLAY_NAME}', (& $esc $a.displayName)).
    Replace('{PUBLISHER_DISPLAY_NAME}', (& $esc $cfg.publisherDisplayName)).
    Replace('{DESCRIPTION}', (& $esc $a.description)).
    Replace('{EXECUTABLE}', (& $esc $a.executable)).
    Replace('{PROTOCOL_EXTENSION}', $protocol).
    Replace('{STARTUP_EXTENSION}', $startup)
  if (-not $protocol -and -not $startup) { $manifest = $manifest.Replace('<Extensions></Extensions>', '') }
  [xml]$manifest | Out-Null # a malformed manifest stops here, before makeappx
  [IO.File]::WriteAllText((Join-Path $work 'AppxManifest.xml'), $manifest, (New-Object Text.UTF8Encoding $false))

  $makeappx = Get-ChildItem "${env:ProgramFiles(x86)}\Windows Kits\10\bin\*\x64\makeappx.exe" -ErrorAction SilentlyContinue |
    Sort-Object FullName -Descending | Select-Object -First 1
  if (-not $makeappx) { throw 'makeappx.exe not found: install the Windows SDK.' }
  New-Item -ItemType Directory $Out -Force | Out-Null
  $file = Join-Path (Resolve-Path $Out).Path "$($a.displayName)-$Version-windows-$Arch-store.msix"
  & $makeappx.FullName pack /o /d $work /p $file
  if ($LASTEXITCODE) { throw "makeappx failed ($LASTEXITCODE)" }
  Write-Host "Wrote $file (package version $msixVersion). Upload it in Partner Center; the Store signs it."
} finally {
  Remove-Item $work -Recurse -Force -ErrorAction SilentlyContinue
}
