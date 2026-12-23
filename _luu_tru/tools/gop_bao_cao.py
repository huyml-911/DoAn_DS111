"""Gộp các bản nháp bao_cao/noi_dung/*.md thành một file Markdown theo đúng thứ tự mục của template.

- bỏ ghi chú biên tập (<!-- -->, dòng trích dẫn ">") ;
- heading: bỏ số tự đánh (Word tự đánh số theo style Heading 1/2), tên Heading 1 viết hoa như template;
- đánh số lại Hình và Bảng liên tục theo thứ tự xuất hiện, sửa luôn các chỗ nhắc tới hình/bảng trong văn bản;
- tách phần Tài liệu tham khảo và Phụ lục ra cuối (không tính vào giới hạn 5–10 trang).

Chạy: python -X utf8 tools/gop_bao_cao.py        → bản dài:  bao_cao/nhap/bao_cao_gop.md
      python -X utf8 tools/gop_bao_cao.py --gon  → bản gọn (dùng cho Word): bao_cao/nhap/bao_cao_gon.md
(+ in số chữ từng mục).
Không sửa file nguồn.
"""
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
ND = GOC / 'bao_cao' / 'noi_dung'
RA = GOC / 'bao_cao' / 'nhap'

# (file, tiêu đề Heading 1 sẽ chèn trước, nếu file không tự có Heading 1)
THU_TU = [
    ('muc1_gioi_thieu.md', None),
    ('muc2_mo_ta_du_lieu.md', None),
    ('muc3_phuong_phap.md', None),
    ('muc4_tham_do.md', None),
    ('muc5_ket_qua.md', 'KẾT QUẢ PHÂN TÍCH'),
    ('muc5_3_khuyen_nghi.md', '='),   # '=' : cùng Heading 1 với file trước
    ('muc5_4_dashboard_workbook.md', '='),
    ('muc6_ket_luan.md', None),
]
# bản gọn (bao_cao/noi_dung_gon/): mỗi file tự có Heading 1; phu_luc_bang.md nối sau phụ lục phân công
THU_TU_GON = [(f, None) for f in ['muc1_gioi_thieu.md', 'muc2_mo_ta_du_lieu.md', 'muc3_phuong_phap.md',
                                  'muc4_tham_do.md', 'muc5_ket_qua.md', 'muc6_ket_luan.md', 'phu_luc_bang.md']]
TEN_H1 = {'GIỚI THIỆU': 'GIỚI THIỆU', 'MÔ TẢ BỘ DỮ LIỆU': 'MÔ TẢ BỘ DỮ LIỆU', 'PHƯƠNG PHÁP PHÂN TÍCH': 'PHƯƠNG PHÁP PHÂN TÍCH',
          'PHÂN TÍCH THĂM DÒ': 'PHÂN TÍCH THĂM DÒ', 'KẾT LUẬN': 'KẾT LUẬN'}
RE_HEAD = re.compile(r'^(#+)\s*(?:\d+(?:\.\d+)*\.?\s+)?(.*?)\s*$')
RE_CAP = re.compile(r'^[*_]{1,2}Hình\s+(5\.x|[0-9]+)\.?[*_]{0,2}\s*(.*?)[*_]{0,2}\s*$')
RE_IMG = re.compile(r'^!\[[^\]]*\]\(([^)]+)\)(\{width=[^}]+\})?')
RE_PATH = re.compile(r'`?(bao_cao/hinh/[^`)\s]+\.png)`?')
RE_BANG_CAP = re.compile(r'^[*_]{1,2}Bảng\s+(\d+)\.\s*(.*?)[*_]{0,2}\s*$')


def lam_sach(text):
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    return [l for l in text.split('\n') if not l.lstrip().startswith('>')]


def chinh_heading(lines, muc_toi_thieu):
    levels = [len(m.group(1)) for l in lines if (m := RE_HEAD.match(l)) and l.startswith('#')]
    if not levels:
        return lines
    dich = muc_toi_thieu - min(levels)
    out = []
    for l in lines:
        m = RE_HEAD.match(l) if l.startswith('#') else None
        if m:
            lv = len(m.group(1)) + dich
            ten = m.group(2)
            if lv == 1:
                ten = TEN_H1.get(ten.upper().replace('LỆU', 'LIỆU'), ten.upper())
            out.append('#' * lv + ' ' + ten)
        else:
            out.append(l)
    return out


def rong_cot_bang(text):
    """Đặt độ rộng cột bảng theo độ dài nội dung (pandoc lấy tỉ lệ từ số dấu '-' ở dòng phân cách)."""
    L = text.split('\n'); i = 0
    while i < len(L):
        if L[i].startswith('|') and i + 1 < len(L) and re.match(r'^\|[\s:|-]+\|$', L[i + 1]):
            j = i
            while j < len(L) and L[j].startswith('|'):
                j += 1
            hang = [[c.strip() for c in l.strip().strip('|').split('|')] for k, l in enumerate(L[i:j]) if k != 1]
            n = len(hang[0])
            dai = [max(len(h[c]) if c < len(h) else 0 for h in hang) for c in range(n)]
            can = [c.strip() for c in L[i + 1].strip().strip('|').split('|')]
            w = [min(max(d, 11), 34) for d in dai]
            L[i + 1] = '|' + '|'.join(('-' * (x - 1) + ':') if c.endswith(':') else '-' * x for x, c in zip(w, can)) + '|'
            i = j
        else:
            i += 1
    return '\n'.join(L)


def main():
    gon = '--gon' in sys.argv
    nguon = GOC / 'bao_cao' / ('noi_dung_gon' if gon else 'noi_dung')
    thu_tu = THU_TU_GON if gon else THU_TU
    RA.mkdir(parents=True, exist_ok=True)
    than, cuoi = [], []          # thân bài / phần cuối (TLTK, phụ lục)
    so_hinh, so_bang = 0, 0
    map_hinh = {}                 # nhãn cũ ('07', '5.x') -> số mới
    dem_chu = {}
    for ten_file, h1 in thu_tu:
        lines = lam_sach((nguon / ten_file).read_text(encoding='utf-8'))
        if h1 and h1 != '=':
            than += [f'# {h1}', '']
        lines = chinh_heading(lines, 2 if h1 else 1)
        # bảng: đánh số theo từng file
        map_bang = {}
        for l in lines:
            m = RE_BANG_CAP.match(l.strip())
            if m and m.group(1) not in map_bang:
                so_bang += 1
                map_bang[m.group(1)] = so_bang
        out, i = [], 0
        while i < len(lines):
            l = lines[i]
            m_img = RE_IMG.match(l.strip())
            m_cap = RE_CAP.match(l.strip())
            if m_img or (m_cap and RE_PATH.search(l)):
                # hình: ảnh + dòng chú thích ngay sau (hoặc chú thích có sẵn đường dẫn)
                rong = '{width=15cm}'
                if m_img:
                    duong_dan = m_img.group(1)
                    rong = m_img.group(2) or rong
                    j = i + 1
                    while j < len(lines) and not lines[j].strip():
                        j += 1
                    m_cap = RE_CAP.match(lines[j].strip()) if j < len(lines) else None
                    i = j + 1 if m_cap else i + 1
                else:
                    duong_dan = '../../' + RE_PATH.search(l).group(1)
                    i += 1
                so_hinh += 1
                nhan = m_cap.group(1) if m_cap else f'?{so_hinh}'
                map_hinh[nhan] = so_hinh
                chu_thich = RE_PATH.sub('', m_cap.group(2) if m_cap else '').replace('(ảnh: )', '').replace('()', '').strip(' .')
                duong_dan = duong_dan.replace('../hinh/', '../../bao_cao/hinh/') if duong_dan.startswith('../hinh/') else duong_dan
                out += [f'![Hình {so_hinh}. {chu_thich}.]({duong_dan}){rong}', '']
                continue
            out.append(l)
            i += 1
        text = '\n'.join(out)
        for cu, moi in map_bang.items():
            text = re.sub(rf'Bảng {cu}\b', f'Bảng @{moi}', text)
        text = text.replace('Bảng @', 'Bảng ')
        # tách TLTK, phụ lục ra cuối
        if ten_file == 'phu_luc_bang.md':
            cuoi.append(text)
            continue
        if ten_file == 'muc6_ket_luan.md':
            k = text.upper().find('# TÀI LIỆU THAM KHẢO')
            text, phan_cuoi = text[:k], text[k:]
            phan_cuoi = phan_cuoi.replace('# Tài liệu tham khảo', '# TÀI LIỆU THAM KHẢO').replace('# PHỤ LỤC: PHÂN CÔNG NHIỆM VỤ', '# PHỤ LỤC PHÂN CÔNG NHIỆM VỤ').replace('# Phụ lục: phân công nhiệm vụ', '# PHỤ LỤC PHÂN CÔNG NHIỆM VỤ')
            cuoi.append(phan_cuoi)
        dem_chu[ten_file] = len(re.sub(r'[#*_|`$\\-]', ' ', re.sub(r'!\[.*?\]\(.*?\)\{.*?\}', '', text)).split())
        than.append(text.strip() + '\n')
    toan = '\n\n'.join(than)
    nhac_cu = set(re.findall(r'Hình (\d{2}|5\.x)\b', re.sub(r'!\[Hình \d+\..*?\]\(.*?\)\{width=[^}]+\}', '', toan)))
    # sửa chỗ nhắc hình trong văn bản (Hình 09 -> Hình 7 ...), không đụng chú thích đã đánh số mới
    def doi(m):
        cu = m.group(1)
        return f'Hình {map_hinh[cu]}' if cu in map_hinh else m.group(0)
    phan = re.split(r'(!\[Hình \d+\..*?\]\(.*?\)\{width=[^}]+\})', toan)
    toan = ''.join(p if p.startswith('![Hình') else re.sub(r'Hình (\d{2}|5\.x)\b', doi, p) for p in phan)
    con_sot = sorted(nhac_cu - set(map_hinh))
    ket_qua = toan.rstrip() + '\n\n' + '\n\n'.join(cuoi)
    ket_qua = re.sub(r'\n{3,}', '\n\n', ket_qua)
    ket_qua = rong_cot_bang(ket_qua)
    ten_ra = RA / ('bao_cao_gon.md' if gon else 'bao_cao_gop.md')
    ten_ra.write_text(ket_qua, encoding='utf-8')
    print('Đã ghi', ten_ra)
    print('Số hình:', so_hinh, '| số bảng:', so_bang, '| map hình:', map_hinh)
    if con_sot:
        print('CẢNH BÁO: còn nhắc tới hình không có trong báo cáo:', con_sot)
    for k, v in dem_chu.items():
        print(f'  {k:32s} {v:5d} chữ')
    print('  TỔNG thân bài', sum(dem_chu.values()), 'chữ')


if __name__ == '__main__':
    main()
