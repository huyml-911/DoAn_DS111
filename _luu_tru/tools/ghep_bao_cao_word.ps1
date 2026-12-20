# Ghép bản Word chính thức: chép template của thầy, điền bìa + header/footer, thay nội dung section 2 (thân bài)
# và section 3 (tài liệu tham khảo, phụ lục) bằng các phần pandoc đã tạo. Gọi từ tools/tao_bao_cao_word.py.
# File lưu UTF-8 có BOM để Windows PowerShell đọc đúng tiếng Việt.
param([string]$template, [string]$nhap, [string]$out)
$ErrorActionPreference = 'Stop'
Copy-Item -LiteralPath $template -Destination $out -Force
$w = New-Object -ComObject Word.Application; $w.Visible = $false; $w.DisplayAlerts = 0
function TimDoan($d, [string]$chu, [switch]$dung, [switch]$dau) {
  foreach ($p in $d.Paragraphs) { $t = $p.Range.Text.Trim()
    if (($dung -and $t -eq $chu) -or ($dau -and $t.StartsWith($chu)) -or (-not $dung -and -not $dau -and $t.Contains($chu))) { return $p } }
  throw "Không thấy đoạn: $chu"
}
function ThayTrongVung($rng, [string]$tim, [string]$thay) {
  $f = $rng.Find; $f.ClearFormatting(); $f.Replacement.ClearFormatting()
  $null = $f.Execute($tim, $true, $false, $false, $false, $false, $true, 0, $false, $thay, 2)
}
try {
  $d = $w.Documents.Open($out)
  $tl = Join-Path $nhap '_phan_tltk.docx'; $pc = Join-Path $nhap '_phan_phan_cong.docx'
  $pb = Join-Path $nhap '_phan_phu_luc_bang.docx'; $tb = Join-Path $nhap '_phan_than_bai.docx'

  # ---- Section 3: phụ lục, tài liệu tham khảo (làm từ dưới lên để vị trí phía trên không đổi)
  $pr = TimDoan $d 'ĐỌC KỸ THÔNG TIN SAU'
  $d.Range($pr.Range.Start, $d.Content.End - 1).Delete() | Out-Null
  $pp = TimDoan $d 'PHỤ LỤC PHÂN CÔNG NHIỆM VỤ' -dung
  $d.Range($pp.Range.End, $d.Content.End - 1).Delete() | Out-Null
  $d.Range($d.Content.End - 1, $d.Content.End - 1).InsertFile($pc)
  $r2 = $d.Range($d.Content.End - 1, $d.Content.End - 1)
  $r2.FormattedText = $pp.Range.FormattedText
  $d.Range($r2.Start, $r2.End - 1).Text = 'PHỤ LỤC BẢNG SỐ LIỆU'
  $d.Range($d.Content.End - 1, $d.Content.End - 1).InsertFile($pb)
  $pt = TimDoan $d 'TÀI LIỆU THAM KHẢO' -dung
  $pp = TimDoan $d 'PHỤ LỤC PHÂN CÔNG NHIỆM VỤ' -dung
  $d.Range($pt.Range.End, $pp.Range.Start).Delete() | Out-Null
  $pp = TimDoan $d 'PHỤ LỤC PHÂN CÔNG NHIỆM VỤ' -dung
  $d.Range($pp.Range.Start, $pp.Range.Start).InsertFile($tl)

  # ---- Section 2: thân bài
  $s2 = $d.Sections.Item(2)
  $d.Range($s2.Range.Start, $s2.Range.End - 1).Delete() | Out-Null
  $s2 = $d.Sections.Item(2)
  $d.Range($s2.Range.Start, $s2.Range.Start).InsertFile($tb)
  # thân bài bắt đầu trang mới sau bìa, đánh số trang từ 1 (bìa không đánh số)
  $s2 = $d.Sections.Item(2); $s2.PageSetup.SectionStart = 2
  foreach ($k in 1, 2, 3) { $pn = $s2.Footers.Item($k).PageNumbers; $pn.RestartNumberingAtSection = $true; $pn.StartingNumber = 1 }

  # ---- Bìa
  ThayTrongVung $d.Content 'TÊN ĐỀ TÀI (CHỮ IN HOA, TỐI ĐA 3 DÒNG)' 'PHÂN TÍCH GIÁ VÀ LƯỢT BÁN TAI NGHE BLUETOOTH TRÊN LAZADA THEO GÓC NHÌN NGƯỜI MUA'
  $cy = TimDoan $d 'mẫu RÚT GỌN'
  $cy.Range.Delete() | Out-Null
  ThayTrongVung $d.Content 'Nhóm …' 'Nhóm 30 – Lớp DS111.R11'
  ThayTrongVung $d.Content 'Sinh viên thực hiện: (KHÔNG ghi GVHD)' 'Sinh viên thực hiện:'
  $tp = TimDoan $d 'TP. HỒ CHÍ MINH' -dau
  $d.Range($tp.Range.Start, $tp.Range.End - 1).Text = 'TP. HỒ CHÍ MINH – 12/2026'
  $tv = @{ '1' = @('Đào Xuân Minh Trí', '24521826', 'KHMT'); '2' = @('Phan Minh Trí', '24521843', 'KHMT'); '3' = @('Lê Minh Huy', '24520667', 'KHMT') }
  $t = $d.Tables.Item(1)
  for ($r = $t.Rows.Count; $r -ge 1; $r--) {
    try { $stt = $t.Cell($r, 1).Range.Text -replace '[\r\a\s]', '' } catch { continue }
    if ($tv.ContainsKey($stt)) { for ($c = 0; $c -lt 3; $c++) { $t.Cell($r, $c + 2).Range.Text = $tv[$stt][$c] } }
    elseif ($stt -eq '4' -or $stt -eq '5') { $t.Rows.Item($r).Delete() }
  }

  # ---- Header, footer
  foreach ($s in $d.Sections) { foreach ($k in 1, 2, 3) {
    ThayTrongVung $s.Headers.Item($k).Range 'IE313' 'DS111'
    ThayTrongVung $s.Footers.Item($k).Range 'Họ tên SV thứ 1 – Họ tên SV thứ 2' 'Đào X.M. Trí – Phan M. Trí – Lê M. Huy'
  } }

  # ---- Định dạng theo mẫu của thầy
  $batDau = $d.Sections.Item(1).Range.End
  # chữ trong bảng nội dung (bỏ bảng bìa): style BT, cỡ 11, giãn đơn, không thụt đầu dòng; bảng rộng hết khổ, có kẻ, giữ liền với chú thích bên dưới
  for ($i = 2; $i -le $d.Tables.Count; $i++) {
    $x = $d.Tables.Item($i); $x.PreferredWidthType = 2; $x.PreferredWidth = 100; $x.Borders.Enable = $true
    $x.Rows.Item(1).Range.Font.Bold = $true; $x.Rows.Item(1).HeadingFormat = -1; $x.Rows.AllowBreakAcrossPages = 0
    $rg = $x.Range; $rg.Font.Size = 11
    $pf = $rg.ParagraphFormat; $pf.FirstLineIndent = 0; $pf.LeftIndent = 0; $pf.SpaceBefore = 0; $pf.SpaceAfter = 0; $pf.LineSpacingRule = 0; $pf.KeepWithNext = -1; $pf.Alignment = 0
  }
  foreach ($p in $d.Paragraphs) {
    if ($p.Range.Start -lt $batDau) { continue }
    $t = $p.Range.Text.Trim()
    if ($p.Range.InlineShapes.Count -gt 0) { $p.Alignment = 1; $p.FirstLineIndent = 0; $p.KeepWithNext = -1; continue }   # ảnh: căn giữa, đi cùng chú thích
    if ($t -match '^(Hình|Bảng) (PL)?\d+\.') {   # chú thích: như mẫu "Hình 1. ..." / "Bảng 1. ...": BT, căn giữa, nghiêng
      $p.Style = 'BT'; $p.Alignment = 1; $p.FirstLineIndent = 0; $p.Range.Font.Italic = $true; $p.Range.Font.Bold = $false
    }
    if ($t -eq 'PHỤ LỤC BẢNG SỐ LIỆU' -or $t -eq 'PHỤ LỤC PHÂN CÔNG NHIỆM VỤ') { $p.KeepWithNext = -1 }
  }
  $d.Fields.Update() | Out-Null
  $d.Save()

  # ---- Đếm trang
  $d.Repaginate()
  $s2 = $d.Sections.Item(2); $s3 = $d.Sections.Item(3)
  $dau = $d.Range($s2.Range.Start, $s2.Range.Start).Information(3)
  $cuoiR = $d.Range($s2.Range.End - 2, $s2.Range.End - 2)
  $cuoi = $cuoiR.Information(3); $cao = [math]::Round($cuoiR.Information(6) / 72 * 2.54, 1)
  "BAN WORD: $out"
  "Tong so trang: $($d.ComputeStatistics(2)); so bang: $($d.Tables.Count); so hinh: $($d.InlineShapes.Count)"
  "Than bai (section 2): trang $dau den trang $cuoi -> $($cuoi - $dau + 1) trang; dong cuoi cach mep tren $cao cm"
  "TLTK + phu luc (section 3): tu trang $($d.Range($s3.Range.Start, $s3.Range.Start).Information(3))"
  foreach ($p in $d.Paragraphs) { if ($p.Style.NameLocal -eq 'Heading 1') { "  {0} {1} -> trang {2}" -f $p.Range.ListFormat.ListString, $p.Range.Text.Trim(), $p.Range.Information(3) } }
  $d.Close()
} finally { $w.Quit() }
