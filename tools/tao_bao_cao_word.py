"""Tạo bản Word chính thức bao_cao/Nhom30_Bao_cao.docx từ bản gọn (bao_cao/noi_dung_gon/) và đúng file template của thầy.

Các bước:
  1. tools/gop_bao_cao.py --gon  → bao_cao/nhap/bao_cao_gon.md
  2. tách 4 phần (thân bài, tài liệu tham khảo, phụ lục phân công, phụ lục bảng) → pandoc → bao_cao/nhap/_phan_*.docx
     (pandoc dùng template làm --reference-doc + tools/style_template.lua để gán style BT, G1, G2, TLTK)
  3. tools/ghep_bao_cao_word.ps1 (Word): chép template, điền bìa, header/footer, thay nội dung 2 section bằng 4 phần trên,
     định dạng bảng, rồi in số trang.

Chạy (cần Pandoc và Microsoft Word):  python -X utf8 tools/tao_bao_cao_word.py
"""
import re
import subprocess
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
NHAP = GOC / 'bao_cao' / 'nhap'
TEMPLATE = GOC.parent / 'Template của thầy' / 'Template_DS111.docx'
RA = GOC / 'bao_cao' / 'Nhom30_Bao_cao.docx'
LUA = GOC / 'tools' / 'style_template.lua'


def chay(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', **kw)
    if r.returncode != 0:
        print(r.stdout, r.stderr)
        sys.exit(f'Lỗi khi chạy: {cmd[0]}')
    return r.stdout


def main():
    if not TEMPLATE.exists():
        sys.exit(f'Không thấy template: {TEMPLATE}')
    print(chay([sys.executable, '-X', 'utf8', str(GOC / 'tools' / 'gop_bao_cao.py'), '--gon']).splitlines()[0])
    md = (NHAP / 'bao_cao_gon.md').read_text(encoding='utf-8')
    k_tl = md.index('# TÀI LIỆU THAM KHẢO')
    k_pc = md.index('# PHỤ LỤC PHÂN CÔNG NHIỆM VỤ')
    k_pb = md.index('# PHỤ LỤC BẢNG SỐ LIỆU')
    phan = {
        'than_bai': md[:k_tl],
        'tltk': md[k_tl:k_pc].split('\n', 1)[1],
        'phan_cong': md[k_pc:k_pb].split('\n', 1)[1],
        'phu_luc_bang': md[k_pb:].split('\n', 1)[1],
    }
    # pandoc trên Windows không đọc được đối số có dấu tiếng Việt → chép template ra tên không dấu, dùng đường dẫn tương đối
    import shutil
    shutil.copyfile(TEMPLATE, NHAP / '_template.docx')
    for ten, noi_dung in phan.items():
        (NHAP / f'_phan_{ten}.md').write_text(noi_dung, encoding='utf-8')
        cmd = ['pandoc', f'_phan_{ten}.md', '-f', 'markdown', '-t', 'docx', '--columns=60',
               '--reference-doc=_template.docx', '--lua-filter=../../tools/style_template.lua', '-o', f'_phan_{ten}.docx']
        if ten == 'tltk':
            cmd += ['-M', 'tltk=true']
        chay(cmd, cwd=NHAP)
    out = chay(['powershell.exe', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-Command',
                '[Console]::OutputEncoding=[Text.Encoding]::UTF8; & '
                f"'{GOC / 'tools' / 'ghep_bao_cao_word.ps1'}' '{TEMPLATE}' '{NHAP}' '{RA}'"])
    print(out.strip())


if __name__ == '__main__':
    main()
