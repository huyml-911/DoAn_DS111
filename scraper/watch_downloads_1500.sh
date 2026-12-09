#!/bin/bash
# Theo dõi Downloads cho đợt mở rộng 1500: file lz1500_chitiet_*.json mới (chưa có trong details_dom)
# -> chép vào data/raw/details_dom, chạy gop_du_lieu_1500.py rồi sua_loi_dot2.py.
# Xử lý file dữ liệu TRƯỚC, file STATUS SAU (STATUS đứng trước 'b' theo bảng chữ cái nên trước đây bị dừng sớm).
export PYTHONIOENCODING=utf-8
DL="/c/Users/ADMIN/Downloads"
DST="/c/Users/Public/Documents/UIT/UIT/DS111/DoAn_DS111/data/raw/details_dom"
SCR="/c/Users/Public/Documents/UIT/UIT/DS111/DoAn_DS111/scraper"
while true; do
  moi=0
  for f in "$DL"/lz1500_chitiet_b*.json; do
    [ -e "$f" ] || continue
    name=$(basename "$f")
    [ -e "$DST/$name" ] && continue
    sleep 3
    cp "$f" "$DST/$name"; moi=1
    res=$(cd "$SCR" && python gop_du_lieu_1500.py 2>&1 | tail -1 | tr '\n' ' '; python sua_loi_dot2.py 2>&1 | grep -E "timeout:" | tr '\n' ' ')
    echo "MERGED $name :: $res"
  done
  for f in "$DL"/lz1500_chitiet_STATUS*.json; do
    [ -e "$f" ] || continue
    name=$(basename "$f")
    [ -e "$DST/$name" ] && continue
    sleep 5
    # gom nốt file dữ liệu tải cùng lúc với file STATUS
    for g in "$DL"/lz1500_chitiet_b*.json; do
      n=$(basename "$g"); [ -e "$DST/$n" ] && continue
      cp "$g" "$DST/$n"
      res=$(cd "$SCR" && python gop_du_lieu_1500.py 2>&1 | tail -1 | tr '\n' ' '; python sua_loi_dot2.py 2>&1 | grep -E "timeout:" | tr '\n' ' ')
      echo "MERGED $n :: $res"
    done
    cp "$f" "$DST/$name"
    echo "STATUS $name $(cat "$DST/$name")"
    exit 0
  done
  sleep 15
done
