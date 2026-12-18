<#
.SYNOPSIS
PowerShell runner for standalone skill repository uxd-ux-microcopy-error-messages.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/uxd-ux-microcopy-error-messages'
)

$ErrorActionPreference = 'Stop'
$SkillId = '283'
$SkillSlug = 'uxd-ux-microcopy-error-messages'
$RepoUrl = 'https://github.com/vbc-official/uxd-ux-microcopy-error-messages.git'

$RequiredInputs = @(
    @{ Field = 'UI Context & Trigger'; Detail = 'Where the copy appears (button, modal, inline validation, toast, tooltip) and what triggered it.' },
    @{ Field = 'Brand Voice Attributes'; Detail = 'Tone guidelines (e.g., calm, direct, encouraging, formal vs. conversational).' },
    @{ Field = 'Character / Space Budget'; Detail = 'Max width or line limits on mobile buttons, table headers, and banners.' },
    @{ Field = 'Localization Constraints'; Detail = 'Target languages (German/Vietnamese/French expansion ~25-35%) and pluralization needs.' }
)
$Checklist = @(
    'Before/after microcopy table covering buttons, labels, helper text, and confirmation modals.',
    'Error message catalog mapped to system error codes with human-readable fixes.',
    'Product terminology glossary locking canonical nouns and verbs.',
    'Localization readiness check confirming no concatenated sentence fragments or cramped buttons.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Writing Clear, Actionable UI Microcopy, Labels, and Error Messages'
            Category = 'UI/UX & Design Systems'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
