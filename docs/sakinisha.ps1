# Husakinisha Chatu kwenye Windows.
#
#   irm https://pro-cms.github.io/chatu/sakinisha.ps1 | iex
#
# Chatu huwekwa ndani ya %USERPROFILE%\.chatu. Kuiondoa: futa saraka hiyo.
$ErrorActionPreference = "Stop"

$Chanzo = if ($env:CHATU_CHANZO) { $env:CHATU_CHANZO } else { "chatu[tovuti] @ https://github.com/pro-cms/chatu/archive/refs/heads/main.zip" }
$Mahali = Join-Path $env:USERPROFILE ".chatu"
$Amri = Join-Path $Mahali "Scripts"

function Tafuta-Python {
    $majaribio = @(@("py", "-3.14"), @("py", "-3.13"), @("py", "-3.12"), @("python"), @("python3"))
    foreach ($jaribio in $majaribio) {
        $jina = $jaribio[0]
        $hoja = @($jaribio | Select-Object -Skip 1)
        if (Get-Command $jina -ErrorAction SilentlyContinue) {
            try {
                & $jina @hoja -c "import sys, venv; sys.exit(not ((3, 12) <= sys.version_info[:2]))" 2>$null
                if ($LASTEXITCODE -eq 0) { return ,$jaribio }
            } catch { }
        }
    }
    return $null
}

Write-Host "Inasakinisha Chatu ndani ya $Mahali ..."
if (Test-Path $Mahali) { Remove-Item -Recurse -Force $Mahali }

$Python = Tafuta-Python
if ($Python) {
    $jina = $Python[0]
    $hoja = @($Python | Select-Object -Skip 1)
    & $jina @hoja -m venv $Mahali
    & (Join-Path $Amri "python.exe") -m pip install --quiet --disable-pip-version-check --upgrade pip
    & (Join-Path $Amri "python.exe") -m pip install --quiet --disable-pip-version-check $Chanzo
} else {
    # Hakuna Python 3.12+ kwenye kompyuta: zana ya uv huileta yenyewe.
    if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
        Write-Host "Python 3.12 haipo; inapakua zana ya uv itakayoileta ..."
        Invoke-RestMethod https://astral.sh/uv/install.ps1 | Invoke-Expression
        $env:Path = (Join-Path $env:USERPROFILE ".local\bin") + ";" + $env:Path
    }
    uv venv --quiet --python 3.13 $Mahali
    uv pip install --quiet --python (Join-Path $Amri "python.exe") $Chanzo
}
if ($LASTEXITCODE -ne 0) { throw "Kusakinisha kumeshindikana. Kagua mtandao wako kisha jaribu tena." }

# Ongeza saraka ya amri kwenye PATH ya mtumiaji.
$Njia = [Environment]::GetEnvironmentVariable("Path", "User")
if (-not ($Njia -split ";" | Where-Object { $_ -eq $Amri })) {
    [Environment]::SetEnvironmentVariable("Path", "$Amri;$Njia", "User")
}
$env:Path = "$Amri;$env:Path"

Write-Host ""
Write-Host ("Tayari! " + (& (Join-Path $Amri "chatu.exe") onyesha toleo) + " imesakinishwa.")
& (Join-Path $Amri "chatu.exe") sakinisha kihariri | Out-Null
if ($LASTEXITCODE -eq 0) { Write-Host "Rangi na msaada wa Chatu vimewekwa kwenye kihariri chako (VS Code)." }
Write-Host ""
Write-Host "Fungua dirisha jipya la PowerShell, kisha andika:"
Write-Host "  chatu                    kuanza kuandika na kujaribu"
Write-Host "  chatu onyesha somo 1     kusoma somo la kwanza"
Write-Host "  chatu onyesha msaada     kuona amri zote"
