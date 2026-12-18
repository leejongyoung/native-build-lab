$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true
Set-Location $PSScriptRoot
[System.Environment]::OSVersion.VersionString
[System.Runtime.InteropServices.RuntimeInformation]::OSArchitecture
cmake --version
cmake -S . -B build -A x64
cmake --build build --config Release --parallel 4
ctest --test-dir build -C Release --no-tests=error --output-on-failure
cmake --install build --config Release --prefix dist
$probe = & ./dist/bin/probe-cli.exe --json | ConvertFrom-Json
if ($probe.status -ne 'ready' -or $probe.bits -ne 64) { throw 'Unexpected CLI result' }
$gui = Start-Process -FilePath ./dist/bin/probe-gui.exe -Wait -PassThru
if ($gui.ExitCode -ne 0) { throw "GUI exit code $($gui.ExitCode)" }
Compress-Archive -Path dist/bin -DestinationPath windows-x64.zip -Force
