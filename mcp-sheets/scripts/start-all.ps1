
$Profiles = @(
    "marketing-sales",
    "production-control",
    "ppic"
)

$Script = Join-Path $PSScriptRoot "start.ps1"

foreach ($Profile in $Profiles) {

    Start-Process powershell.exe -ArgumentList @(
        "-NoExit",
        "-NoProfile",
        "-ExecutionPolicy",
        "Bypass",
        "-File",
        "`"$Script`"",
        $Profile
    )
}
