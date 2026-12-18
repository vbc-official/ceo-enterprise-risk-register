<#
.SYNOPSIS
PowerShell runner for standalone skill repository ceo-enterprise-risk-register.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ceo-enterprise-risk-register'
)

$ErrorActionPreference = 'Stop'
$SkillId = '483'
$SkillSlug = 'ceo-enterprise-risk-register'
$RepoUrl = 'https://github.com/vbc-official/ceo-enterprise-risk-register.git'

$RequiredInputs = @(
    @{ Field = 'Kế hoạch kinh doanh & Quy trình lõi'; Detail = 'Các mục tiêu chiến lược năm, chuỗi cung ứng, hệ thống IT và các hợp đồng trọng yếu.' },
    @{ Field = 'Lịch sử sự cố 24 tháng qua'; Detail = 'Các sự cố đã từng xảy ra (truy thu thuế, mất điện/hệ thống, khiếu nại khách hàng, nghỉ việc hàng loạt...).' },
    @{ Field = 'Danh sách đối tác & Khách hàng tập trung'; Detail = 'Tỷ trọng doanh thu từ top 5 khách hàng và tỷ trọng phụ thuộc vào top 5 nhà cung cấp.' },
    @{ Field = 'Khẩu vị rủi ro (Risk Appetite) của HĐQT'; Detail = 'Mức độ tổn thất tài chính hoặc uy tín tối đa mà doanh nghiệp chấp nhận được.' }
)
$Checklist = @(
    'Sổ đăng ký rủi ro doanh nghiệp (Enterprise Risk Register) đầy đủ 5 nhóm trụ cột.',
    'Bản đồ nhiệt rủi ro (Risk Heatmap 5x5) thể hiện Top 10 rủi ro ưu tiên.',
    'Bảng Chỉ báo cảnh báo sớm (KRI) kèm ngưỡng kích hoạt hành động.',
    'Phương án dự phòng và duy trì hoạt động liên tục (BCP) cho Top 5 rủi ro nghiêm trọng.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Xây dựng Sổ đăng ký rủi ro doanh nghiệp (ERM) và phương án dự phòng'
            Category = 'Chiến lược CEO, Quản trị & Khởi nghiệp'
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
