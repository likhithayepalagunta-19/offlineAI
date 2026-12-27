$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot

function Assert-NetworkDisconnected {
    $connected = @(Get-NetAdapter -Physical | Where-Object Status -EQ 'Up')
    $defaultRoutes = @(Get-NetRoute -PolicyStore ActiveStore | Where-Object {
        $_.DestinationPrefix -in '0.0.0.0/0', '::/0' -and $_.InterfaceIndex -ne 1
    })
    if ($connected.Count -gt 0 -or $defaultRoutes.Count -gt 0) {
        throw 'External network may be available. Unplug Ethernet, disable Wi-Fi/tethering and disconnect VPN before retesting.'
    }
}

Assert-NetworkDisconnected
$started = Get-Date
$local = 'http://127.0.0.1:8080'
$home = Invoke-WebRequest -UseBasicParsing -Uri "$local/" -TimeoutSec 10
if ($home.StatusCode -ne 200 -or $home.Content -notmatch 'GR24 Academic Assistant') {
    throw 'Start the local GR24 assistant with networking disconnected before running this check.'
}
$watch = [Diagnostics.Stopwatch]::StartNew()
$answer = Invoke-RestMethod -Uri "$local/answer" -Method Post -ContentType 'application/json' -TimeoutSec 200 -Body (
    @{ question = 'Which institution confers the undergraduate B.Tech degree?' } | ConvertTo-Json
)
$seconds = $watch.Elapsed.TotalSeconds
if ($answer.status -ne 'answered' -or $answer.answer -notmatch 'Jawaharlal Nehru Technological University Hyderabad|JNTUH' -or 6 -notin $answer.evidence.page) {
    throw 'Expected a cited answer naming JNTUH on physical PDF page 6.'
}
$eligibility = Invoke-RestMethod -Uri "$local/eligibility" -Method Post -ContentType 'application/json' -TimeoutSec 10 -Body (
    @{ attendance = 65; condonation = 'unknown' } | ConvertTo-Json
)
if ($eligibility.status -ne 'unknown' -or $eligibility.page -ne 7) {
    throw 'Expected unknown condonation with physical PDF page 7.'
}
$pdfStatus = curl.exe -fsS --noproxy '*' --range 0-7 -o NUL -w '%{http_code}' "$local/source.pdf"
if ($LASTEXITCODE -ne 0 -or $pdfStatus -ne '206') { throw 'Local PDF range request failed.' }
Assert-NetworkDisconnected
$output = Join-Path $root ('evaluation/results/offline-' + $started.ToString('yyyyMMdd-HHmmss-fff') + '.json')
[ordered]@{
    started = $started.ToString('o')
    cpu = (Get-CimInstance Win32_Processor | Select-Object -First 1 -ExpandProperty Name).Trim()
    ramBytes = (Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory
    connectivityCheck = 'No physical adapter up or non-loopback default route before and after'
    answerSeconds = $seconds
    answer = $answer
    eligibility = $eligibility
    pdfStatus = $pdfStatus
} | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $output -Encoding UTF8
Write-Host "Network-disabled smoke evidence saved: $output"
