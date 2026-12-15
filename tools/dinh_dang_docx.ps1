# Hoàn thiện file Word do pandoc tạo: style "Bang" cho chữ trong bảng (cỡ 11, giãn dòng đơn, không thụt đầu dòng),
# bảng rộng hết khổ, có đường kẻ; ảnh căn giữa. Chạy: powershell -File tools/dinh_dang_docx.ps1 <đường dẫn .docx>
param([string]$path)
$w = New-Object -ComObject Word.Application; $w.Visible = $false; $w.DisplayAlerts = 0
try {
  $d = $w.Documents.Open($path)
  try { $s = $d.Styles.Item("Bang") } catch { $s = $null }
  if ($s) {
    $s.Font.Size = 11
    $pf = $s.ParagraphFormat
    $pf.LineSpacingRule = 0; $pf.SpaceBefore = 0; $pf.SpaceAfter = 0
    $pf.FirstLineIndent = 0; $pf.LeftIndent = 0
  }
  foreach ($t in $d.Tables) {
    $t.PreferredWidthType = 2; $t.PreferredWidth = 100
    $t.Borders.Enable = $true
    $t.Rows.Item(1).Range.Font.Bold = $true
  }
  foreach ($s2 in $d.InlineShapes) { $s2.Range.ParagraphFormat.Alignment = 1 }
  $d.Save(); $d.Close()
  "da dinh dang: $($d.Tables.Count) bang"
} finally { $w.Quit() }
