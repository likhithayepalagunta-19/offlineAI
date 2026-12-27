param(
    [switch]$Hybrid,
    [ValidateSet('qwen','smol','granite')][string]$Model,
    [string]$Dataset,
    [string]$Output,
    [switch]$Official
)
$ErrorActionPreference = 'Stop'
if ([bool]$Dataset -ne [bool]$Output -or ($Official -and -not $Dataset)) {
    throw 'Supply both -Dataset and -Output for an evaluation run.'
}
if ($Dataset) {
    $Dataset = (Resolve-Path -LiteralPath $Dataset).Path
    $Output = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Output)
}
$root = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $root
$env:PYTHONPATH = Join-Path $root 'src'
$env:PYTHONUTF8 = '1'
$server = Join-Path $root '.local/llama/llama-server.exe'
$python = Join-Path $root '.venv/Scripts/python.exe'
if (-not $Model) {
    $selection = Join-Path $root 'configs/selected-model.txt'
    if (-not (Test-Path $selection)) { throw 'No model has qualified yet. Use -Model for pilot runs.' }
    $Model = (Get-Content $selection -Raw).Trim()
}
$weights = Join-Path $root "models/$Model.gguf"
foreach ($path in @($server, $python, $weights, 'data/documents/gr24.pdf')) {
    if (-not (Test-Path -LiteralPath $path)) { throw "Missing setup asset: $path" }
}
if ($Dataset) {
    $assets = Get-Content configs/assets.json -Raw | ConvertFrom-Json
    if ((Get-FileHash -LiteralPath $weights).Hash -ne $assets.$Model.sha256) {
        throw "Model hash does not match the pinned asset: $Model"
    }
    if ($Hybrid -and (Get-FileHash -LiteralPath $assets.bge.path).Hash -ne $assets.bge.sha256) {
        throw 'Embedding model hash does not match the pinned asset.'
    }
}
function Start-LocalModel($weightsPath, $port, $extra) {
    $argsList = @('-m', ('"' + $weightsPath + '"'), '--host', '127.0.0.1', '--port', $port,
        '-ngl', '0', '-c', '4096', '-t', '4', '-np', '1') + $extra
    return Start-Process -FilePath $server -ArgumentList $argsList -PassThru -WindowStyle Hidden `
        -RedirectStandardOutput ".local/server-$port.out" -RedirectStandardError ".local/server-$port.err"
}
function Wait-LocalModel($process, $port) {
    for ($attempt = 0; $attempt -lt 120; $attempt++) {
        if ($process.HasExited) { throw "Model process exited; see .local/server-$port.err" }
        curl.exe -fs --noproxy '*' --max-time 1 "http://127.0.0.1:$port/health" | Out-Null
        if ($LASTEXITCODE -eq 0) { return }
        Start-Sleep -Seconds 1
    }
    throw "Model did not become ready; see .local/server-$port.err"
}
$processes = @()
$previousKey = $env:LLAMA_API_KEY
try {
    $keyBytes = New-Object byte[] 32
    $rng = [Security.Cryptography.RandomNumberGenerator]::Create()
    try { $rng.GetBytes($keyBytes) } finally { $rng.Dispose() }
    $env:LLAMA_API_KEY = [Convert]::ToBase64String($keyBytes)
    $startTime = [Diagnostics.Stopwatch]::StartNew()
    $chat = Start-LocalModel $weights 8091 @('--reasoning', 'off')
    $processes += $chat
    Wait-LocalModel $chat 8091
    if ($Hybrid) {
        $bge = Join-Path $root 'models/bge.gguf'
        if (-not (Test-Path -LiteralPath $bge)) { throw "Missing setup asset: $bge" }
        $encoder = Start-LocalModel $bge 8092 @('--embedding', '--pooling', 'cls', '-b', '2048', '-ub', '2048')
        $processes += $encoder
        Wait-LocalModel $encoder 8092
        $env:OFFLINE_AI_HYBRID = '1'
    } else {
        $env:OFFLINE_AI_HYBRID = '0'
    }
    if ($Dataset) {
        $idleChatWorkingSet = (Get-Process -Id $chat.Id).WorkingSet64
        $idleEncoderWorkingSet = if ($Hybrid) { (Get-Process -Id $encoder.Id).WorkingSet64 } else { 0 }
        $modelStartupSeconds = $startTime.Elapsed.TotalSeconds
        $options = @()
        if ($Hybrid) { $options += '--hybrid' }
        if ($Official) { $options += '--official' }
        & $python evaluation/run.py $Dataset $Output --model $Model @options
        if ($LASTEXITCODE -ne 0) { throw 'Evaluation exited with an error.' }
        [ordered]@{
            modelStartupSeconds = $modelStartupSeconds
            idleChatWorkingSetBytes = $idleChatWorkingSet
            idleEncoderWorkingSetBytes = $idleEncoderWorkingSet
            chatPeakWorkingSetBytes = (Get-Process -Id $chat.Id).PeakWorkingSet64
            encoderPeakWorkingSetBytes = if ($Hybrid) { (Get-Process -Id $encoder.Id).PeakWorkingSet64 } else { 0 }
        } | ConvertTo-Json | Set-Content -LiteralPath "$Output.memory.json"
    } else {
        & $python -m offline_ai.web
    }
    if ($LASTEXITCODE -ne 0) { throw 'Assistant exited with an error.' }
} finally {
    $processes | Where-Object { -not $_.HasExited } | Stop-Process
    $env:LLAMA_API_KEY = $previousKey
}
