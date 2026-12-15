<#
.SYNOPSIS  Audit AD for common identity risks and export CSVs.
#>
Import-Module ActiveDirectory
$cutoff = (Get-Date).AddDays(-90)
Get-ADUser -Filter {Enabled -eq $true} -Properties LastLogonDate,PasswordNeverExpires |
  Where-Object { $_.LastLogonDate -lt $cutoff } |
  Select Name,SamAccountName,LastLogonDate | Export-Csv .\stale-accounts.csv -NoTypeInformation
Get-ADUser -Filter {PasswordNeverExpires -eq $true -and Enabled -eq $true} |
  Select Name,SamAccountName | Export-Csv .\password-never-expires.csv -NoTypeInformation
Get-ADGroupMember "Domain Admins" -Recursive |
  Select Name,SamAccountName,objectClass | Export-Csv .\domain-admins.csv -NoTypeInformation
Write-Host "Audit complete: review the three CSV files."
