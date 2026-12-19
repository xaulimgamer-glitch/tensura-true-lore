$ErrorActionPreference = "Stop"

$root = $PSScriptRoot
$mods = Join-Path $root "mods"
$modlist = Join-Path $root "modlist.txt"

Write-Host "Monitorando: $mods"

while ($true) {
    $files = @(
        Get-ChildItem -LiteralPath $mods -File -Filter "*.jar" |
            Sort-Object Name |
            Select-Object -ExpandProperty Name
    )

    $content = $files -join "`r`n"

    if ($files.Count -gt 0) {
        $content += "`r`n"
    }

    $previous = if (Test-Path $modlist) {
        [System.IO.File]::ReadAllText($modlist)
    } else {
        $null
    }

    if ($null -eq $previous -or $content -cne $previous) {
        [System.IO.File]::WriteAllText(
            $modlist,
            $content,
            (New-Object System.Text.UTF8Encoding($false))
        )

        Write-Host "[$(Get-Date -Format 'HH:mm:ss')] Modlist atualizada: $($files.Count) mods."
    }

    Start-Sleep -Seconds 2
}
