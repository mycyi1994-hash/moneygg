@echo off
rem Render one m3d shot with Unreal: run_shot.bat <episode> <shot> [map]   e.g. run_shot.bat cooper stairs Cooper_Sky
rem Needs the camera JSON first: output\m3d\unreal\<episode>\<shot>.json  (export_cams)
rem Run from cmd/PowerShell, not Git Bash (Git Bash rewrites /Game/... paths).
setlocal
set EP=%~1
set SHOT=%~2
set MAP=%~3
if "%EP%"=="" set EP=cooper
if "%SHOT%"=="" set SHOT=stairs
if "%MAP%"=="" set MAP=Cooper_Sky
if "%UE%"=="" set UE=D:\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe
if "%UPROJECT%"=="" set UPROJECT=D:\M3D\M3D.uproject
set HERE=%~dp0

echo [1/2] build world, sequence and render config
"%UE%" "%UPROJECT%" -ExecutePythonScript="%HERE%build_shot.py %EP% %SHOT%" -unattended -nosplash
if errorlevel 1 exit /b 1

echo [2/2] Movie Render Queue
"%UE%" "%UPROJECT%" /Game/M3D/Maps/%MAP% -game -LevelSequence=/Game/M3D/Sequences/SEQ_%EP%_%SHOT% ^
  -MoviePipelineConfig=/Game/M3D/Render/MRQ_%EP%_%SHOT% -windowed -resx=1080 -resy=1000 -unattended -nosplash -log
