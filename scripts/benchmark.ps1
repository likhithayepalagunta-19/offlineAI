param(
    [string]$Dataset = 'evaluation/questions/official.json',
    [switch]$CheckOnly
)
$ErrorActionPreference = 'Stop'
$datasetPath = (Resolve-Path -LiteralPath $Dataset).Path
$root = Split-Path -Parent $PSScriptRoot
$cases = ConvertFrom-Json -InputObject (Get-Content -LiteralPath $datasetPath -Raw -Encoding UTF8)
if ($cases.Count -ne 25) { throw 'Expected exactly 25 owner-authored cases.' }
foreach ($category in @{ easy = 10; hard = 10; unanswerable = 5 }.GetEnumerator()) {
    if (@($cases | Where-Object category -CEQ $category.Key).Count -ne $category.Value) {
        throw "Expected $($category.Value) $($category.Key) cases."
    }
}
$ids = @{}
foreach ($case in $cases) {
    if ($case.id -isnot [string] -or [string]::IsNullOrWhiteSpace($case.id) -or $ids.ContainsKey($case.id)) {
        throw 'Each case needs a unique, nonblank string ID.'
    }
    $ids[$case.id] = $true
    if ($case.question -isnot [string] -or [string]::IsNullOrWhiteSpace($case.question)) {
        throw "Missing question: $($case.id)"
    }
    if ($case.pages -isnot [array] -or -not $case.PSObject.Properties['expected']) {
        throw "Each case needs expected and pages fields: $($case.id)"
    }
    if ($case.category -ceq 'unanswerable') {
        if ($null -ne $case.expected -or $case.pages.Count -ne 0) {
            throw "Unanswerable cases require null expected and an empty pages array: $($case.id)"
        }
    } elseif ($case.expected -isnot [string] -or [string]::IsNullOrWhiteSpace($case.expected) -or $case.pages.Count -eq 0) {
        throw "Answerable cases need a reference answer and evidence pages: $($case.id)"
    }
    foreach ($page in $case.pages) {
        if (($page -isnot [int] -and $page -isnot [long]) -or $page -lt 1 -or $page -gt 263) {
            throw "Invalid PDF page: $($case.id)"
        }
    }
}
$hash = (Get-FileHash -LiteralPath $datasetPath -Algorithm SHA256).Hash
Write-Host "Validated owner dataset SHA-256: $hash"
if ($CheckOnly) { return }

if (Get-NetTCPConnection -LocalPort 8091, 8092 -State Listen -ErrorAction SilentlyContinue) {
    throw 'Close any running local model servers before the paired benchmark.'
}
$run = Join-Path $root ('evaluation/results/official-' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff'))
New-Item -ItemType Directory -Path $run | Out-Null
$frozen = Join-Path $run 'frozen-questions.json'
Copy-Item -LiteralPath $datasetPath -Destination $frozen
if ((Get-FileHash -LiteralPath $frozen -Algorithm SHA256).Hash -ne $hash) {
    throw 'The input changed during freeze. Neither arm was started.'
}
[ordered]@{
    started = (Get-Date).ToString('o')
    host = $env:COMPUTERNAME
    cpu = (Get-CimInstance Win32_Processor | Select-Object -First 1 -ExpandProperty Name).Trim()
    ramBytes = (Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory
    datasetSha256 = $hash
    comparison = 'BM25 then hybrid; pinned Granite 4.1 3B on CPU'
} | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $run 'run-info.json') -Encoding UTF8
Write-Host "Frozen inputs and results: $run"
$launcher = Join-Path $PSScriptRoot 'start.ps1'
foreach ($mode in 'baseline', 'hybrid') {
    if ((Get-FileHash -LiteralPath $frozen -Algorithm SHA256).Hash -ne $hash) {
        throw 'Frozen dataset changed. Do not compare the arms.'
    }
    $output = Join-Path $run "$mode.jsonl"
    $options = @()
    if ($mode -eq 'hybrid') { $options += '-Hybrid' }
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File $launcher -Official -Model granite -Dataset $frozen -Output $output @options
    if ($LASTEXITCODE -ne 0) {
        throw "$mode run failed; partial results remain in $run."
    }
}
