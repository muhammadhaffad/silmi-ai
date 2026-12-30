
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet("marketing-sales", "production-control", "ppic")]
    [string]$Profile
)

$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot

$Ports = @{
    "marketing-sales"    = 9004
    "production-control" = 9005
    "ppic" = 9006
}

$Port = $Ports[$Profile]
$Credential = Join-Path $Root "credentials\$Profile.json"
$Executable = Join-Path $Root "node_modules\.bin\mcp-sheets.cmd"

if (!(Test-Path $Credential)) {
    throw "Credential tidak ditemukan: $Credential"
}

if (!(Test-Path $Executable)) {
    throw "MCP Sheets belum diinstal. Jalankan npm install."
}

# Authentication
$env:AUTH_MODE = "service-account"
$env:GOOGLE_SERVICE_ACCOUNT_KEY_FILE = $Credential

# Workaround validasi @mcp-z/oauth-google
$env:GOOGLE_CLIENT_ID = "unused-service-account"

# Server configuration
$env:PORT = "$Port"
$env:LOG_LEVEL = "info"

Set-Location $Root

Write-Host "Starting MCP Sheets: $Profile" -ForegroundColor Green
Write-Host "Authentication: $env:AUTH_MODE"
Write-Host "Credential: $Credential"
Write-Host "Endpoint: http://127.0.0.1:$Port/mcp"

& $Executable --auth=service-account "--port=$Port"

exit $LASTEXITCODE
