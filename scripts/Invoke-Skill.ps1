<#
.SYNOPSIS
PowerShell runner for standalone skill repository agr-epr-packaging-recycling-vn.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/agr-epr-packaging-recycling-vn'
)

$ErrorActionPreference = 'Stop'
$SkillId = '393'
$SkillSlug = 'agr-epr-packaging-recycling-vn'
$RepoUrl = 'https://github.com/vbc-official/agr-epr-packaging-recycling-vn.git'

$RequiredInputs = @(
    @{ Field = 'Doanh thu & giá trị nhập khẩu'; Detail = 'Tổng doanh thu bán hàng và cung cấp dịch vụ năm trước (đối với nhà sản xuất) hoặc tổng giá trị nhập khẩu theo tờ khai hải quan (đối với nhà nhập khẩu) để xét ngưỡng miễn trừ.' },
    @{ Field = 'Ngành hàng & loại bao bì'; Detail = 'Sản phẩm đóng gói thuộc nhóm nào (thực phẩm, đồ uống, hóa mỹ phẩm, nông nghiệp...) và chất liệu bao bì thương phẩm (PET, HDPE, nhựa mềm, giấy carton, lon nhôm, thủy tinh).' },
    @{ Field = 'Khối lượng bao bì đưa ra thị trường'; Detail = 'Tổng khối lượng (kg hoặc tấn) bao bì thương phẩm bán ra thị trường hoặc nhập khẩu trong năm báo cáo (tách riêng bao bì cấp 1 và bao bì ngoài nếu thuộc phạm vi).' },
    @{ Field = 'Phương án thực hiện dự kiến'; Detail = 'Tự tổ chức tái chế (thuê đơn vị tái chế đạt chuẩn/PRO) hay đóng góp tài chính vào Quỹ Bảo vệ môi trường Việt Nam.' }
)
$Checklist = @(
    'Bảng kiểm tra ngưỡng miễn trừ và phân loại danh mục bao bì chịu EPR',
    'Bảng tính Excel khối lượng tái chế bắt buộc và dự toán tiền đóng Quỹ BVMT (`F = R x V x Fs`)',
    'Bảng so sánh chi phí và rủi ro giữa Tự tái chế (qua PRO/Nhà tái chế) và Đóng góp tài chính',
    'Checklist thủ tục kê khai và nộp hồ sơ trên Cổng thông tin EPR Quốc gia trước 31/03'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thực hiện Trách nhiệm mở rộng của nhà sản xuất (EPR) bao bì tại VN'
            Category = 'Nông nghiệp, OCOP, HTX & ESG Xanh'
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
