<#
.SYNOPSIS  Bulk-create AD users from a CSV and add them to department groups.
.NOTES     Run on the domain controller as a Domain Admin. Lab use only.
#>
param(
  [string]$CsvPath = (Join-Path $PSScriptRoot "..\data\users.csv"),
  [string]$Domain  = "kudzuridge.local",
  [string]$OuPath  = "OU=Office,OU=Corp,DC=kudzuridge,DC=local"
)
Import-Module ActiveDirectory

# Prompted at runtime so no password is stored in the repo. Users must change it at first logon.
$tempPassword = Read-Host -AsSecureString "Temporary password for new users"

Import-Csv $CsvPath | ForEach-Object {
  if (Get-ADUser -Filter "SamAccountName -eq '$($_.Username)'" -ErrorAction SilentlyContinue) {
    Write-Warning "$($_.Username) already exists, skipping"; return
  }
  $targetOu = if ($_.Department -eq "Shopfloor") { $OuPath -replace "^OU=Office,", "OU=Plant," } else { $OuPath }
  New-ADUser -Name "$($_.FirstName) $($_.LastName)" `
    -GivenName $_.FirstName -Surname $_.LastName `
    -SamAccountName $_.Username -UserPrincipalName "$($_.Username)@$Domain" `
    -Department $_.Department -Title $_.Title `
    -Path $targetOu -AccountPassword $tempPassword `
    -ChangePasswordAtLogon $true -Enabled $true -ErrorAction Stop
  Add-ADGroupMember -Identity "SG-$($_.Department)" -Members $_.Username -ErrorAction Stop
  Write-Host "Created $($_.Username) -> SG-$($_.Department)"
}
