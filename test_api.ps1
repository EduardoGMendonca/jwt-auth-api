Write-Host "=== Testando JWT Auth API ==="

$baseUrl = "http://127.0.0.1:8000"

$newUserEmail = "usuario$(Get-Random -Minimum 1000 -Maximum 9999)@teste.com"
$newUserPassword = "senha123"

Write-Host "`n== Criando novo usuário =="
$userPayload = @{
    email = $newUserEmail
    password = $newUserPassword
}

Invoke-RestMethod -Uri "$baseUrl/users/" -Method Post -ContentType "application/json" -Body ($userPayload | ConvertTo-Json) -ErrorAction Stop

Write-Host "`n== Login com novo usuário =="

$loginResponse = Invoke-RestMethod -Uri "$baseUrl/auth/token" -Method Post -ContentType "application/x-www-form-urlencoded" -Body @{
    username = $newUserEmail
    password = $newUserPassword
} -ErrorAction Stop

$token = $loginResponse.access_token
Write-Host "Token recebido:" $token

Write-Host "`n== /users/me (válido) =="
Invoke-RestMethod -Uri "$baseUrl/users/me" -Headers @{Authorization = "Bearer $token"} -ErrorAction Stop

Write-Host "`n== /users/me (sem token) =="
Invoke-RestMethod -Uri "$baseUrl/users/me" -ErrorAction Stop

Write-Host "`n== /users/me (token inválido) =="
Invoke-RestMethod -Uri "$baseUrl/users/me" -Headers @{Authorization = "Bearer INVALIDO"} -ErrorAction Stop

Write-Host "`n== /users/ (listar) =="
Invoke-RestMethod -Uri "$baseUrl/users/" -Headers @{Authorization = "Bearer $token"} -ErrorAction Stop

Write-Host "`n== / (raiz) =="
Invoke-RestMethod -Uri "$baseUrl/" -ErrorAction Stop