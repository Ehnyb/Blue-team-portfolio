<#
.SYNOPSIS  Offboard a user: disable, strip group memberships, move to quarantine OU.
#>
param([Parameter(Mandatory)][string]$Username,
      [string]$QuarantineOu = "OU=Disabled,OU=Corp,DC=kudzuridge,DC=local")
Import-Module ActiveDirectory
$ErrorActionPreference = "Stop"
$user = Get-ADUser $Username -Properties MemberOf
Disable-ADAccount $user
$user.MemberOf | ForEach-Object { Remove-ADGroupMember -Identity $_ -Members $user -Confirm:$false }
Move-ADObject $user.DistinguishedName -TargetPath $QuarantineOu
Set-ADUser $user.ObjectGUID -Description "Disabled $(Get-Date -Format s) per offboarding"
Write-Host "Offboarded $Username"
