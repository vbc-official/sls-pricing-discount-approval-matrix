<#
.SYNOPSIS
PowerShell runner for standalone skill repository sls-pricing-discount-approval-matrix.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sls-pricing-discount-approval-matrix'
)

$ErrorActionPreference = 'Stop'
$SkillId = '186'
$SkillSlug = 'sls-pricing-discount-approval-matrix'
$RepoUrl = 'https://github.com/vbc-official/sls-pricing-discount-approval-matrix.git'

$RequiredInputs = @(
    @{ Field = 'Cơ cấu giá vốn & Biên lợi nhuận mục tiêu'; Detail = 'Giá vốn hàng bán (COGS), chi phí triển khai trực tiếp, biên lợi nhuận gộp chuẩn và biên tối thiểu cho phép.' },
    @{ Field = 'Cơ cấu cấp bậc nhân sự'; Detail = 'Các cấp phê duyệt: Sales Executive, Sales Manager/Team Lead, Sales Director, CFO/CEO.' },
    @{ Field = 'Các yếu tố đổi lấy chiết khấu (Value Levers)'; Detail = 'Số lượng mua (Volume), thời hạn cam kết (12/24/36 tháng), tỷ lệ trả trước (Upfront Payment).' },
    @{ Field = 'Lịch sử mức giảm giá thực tế'; Detail = 'Mức chiết khấu trung bình và biên độ giảm giá phổ biến trong các hợp đồng 6 tháng qua.' }
)
$Checklist = @(
    'Bảng Ma trận Chiết khấu và Thẩm quyền phê duyệt (Tier 1, 2, 3, Deal Desk).',
    'Bảng quy đổi điều kiện đối ứng (Give-Get) theo sản lượng, kỳ hạn và thanh toán.',
    'Mẫu phiếu đề nghị duyệt giá nhanh (Deal Approval Request) tích hợp trên CRM.',
    'Báo cáo theo dõi Tỷ lệ chiết khấu trung bình và Biên lợi nhuận gộp theo từng nhân viên.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Xây dựng Ma trận chiết khấu và thẩm quyền duyệt giá bán hàng'
            Category = 'Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng'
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
