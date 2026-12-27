param([switch]$Hybrid, [switch]$Pilot)
$ErrorActionPreference = 'Stop'
$started = [Diagnostics.Stopwatch]::StartNew()
$root = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $root
$env:UV_CACHE_DIR = Join-Path $root '.local/cache'
$env:UV_PYTHON_INSTALL_DIR = Join-Path $root '.local/python'
$env:UV_PYTHON_PREFERENCE = 'only-managed'
$env:UV_PROJECT_ENVIRONMENT = Join-Path $root '.venv'
$env:TMP = Join-Path $root '.local/tmp'
$env:TEMP = $env:TMP
New-Item -ItemType Directory -Force -Path $env:TMP, 'models', 'data/documents' | Out-Null

$assets = Get-Content configs/assets.json -Raw | ConvertFrom-Json
$keys = @('llama', 'pdf')
if ($Pilot) {
    $keys += @('smol', 'granite', 'qwen')
} else {
    if (-not (Test-Path configs/selected-model.txt)) { throw 'No selected model yet. Use -Pilot during qualification.' }
    $keys += (Get-Content configs/selected-model.txt -Raw).Trim()
}
if ($Hybrid) { $keys += 'bge' }

uv sync --locked
if ($LASTEXITCODE -ne 0) { throw 'Dependency setup failed.' }
foreach ($key in $keys) {
    $asset = $assets.$key
    if (-not $asset) { throw "Unknown setup asset: $key" }
    if ((Test-Path -LiteralPath $asset.path) -and (Get-FileHash -LiteralPath $asset.path).Hash -eq $asset.sha256) { continue }
    $partial = "$($asset.path).part"
    $query = if ($asset.url -like 'https://huggingface.co/*') { '?download=true' } else { '' }
    curl.exe -fLSs --retry 2 --connect-timeout 20 --speed-time 90 --speed-limit 1024 "$($asset.url)$query" -o $partial
    if ($LASTEXITCODE -ne 0) { throw "Download failed: $key" }
    if ((Get-FileHash -LiteralPath $partial).Hash -ne $asset.sha256) { throw "Hash mismatch: $key" }
    Move-Item -LiteralPath $partial -Destination $asset.path -Force
}
if (-not (Test-Path .local/llama/llama-server.exe)) {
    Expand-Archive -LiteralPath $assets.llama.path -DestinationPath .local/llama -Force
}
Write-Host ("Asset and dependency setup: {0:N1} seconds (launch not included)." -f $started.Elapsed.TotalSeconds)
