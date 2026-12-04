if (Test-Path -LiteralPath ".\.env.local") {
    Get-Content -LiteralPath ".\.env.local" | ForEach-Object {
        $line = $_.Trim()
        if (-not $line -or $line.StartsWith("#") -or -not $line.Contains("=")) {
            return
        }

        $key, $value = $line.Split("=", 2)
        [Environment]::SetEnvironmentVariable($key.Trim(), $value, "Process")
    }
}

if (-not $env:CATALOG_INITIALIZER_ENABLED) {
    $env:CATALOG_INITIALIZER_ENABLED = "true"
}
if (-not $env:FLYWAY_ENABLED) {
    $env:FLYWAY_ENABLED = "true"
}
if (-not $env:DDL_AUTO) {
    $env:DDL_AUTO = "validate"
}

$env:JAVA_HOME = "E:\Apache NetBeans\jdk"
$env:Path = "$env:JAVA_HOME\bin;$env:Path"

.\mvnw.cmd spring-boot:run
