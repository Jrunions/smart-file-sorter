
param (
    [Parameter(Mandatory = $true)]
    [string]$SourceFolder,

    [Parameter(Mandatory = $true)]
    [string]$TargetFolder
)

Write-Host "------------------------------------"
Write-Host "Running Smart File Sorter"
Write-Host "Source Folder: $SourceFolder"
Write-Host "Target Folder: $TargetFolder"
Write-Host "------------------------------------"

python smart_file_sorter.py "$SourceFolder" "$TargetFolder"