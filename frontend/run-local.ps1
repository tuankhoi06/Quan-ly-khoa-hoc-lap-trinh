param(
    [int]$Port = 3000,
    [string]$ApiBaseUrl = "http://localhost:8080"
)

$env:PORT = $Port.ToString()
$env:BROWSER = "none"
$env:REACT_APP_API_BASE_URL = $ApiBaseUrl

npm.cmd start
