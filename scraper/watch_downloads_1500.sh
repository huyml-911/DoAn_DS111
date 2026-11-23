#!/bin/bash
# Theo dõi Downloads cho đợt mở rộng 1500: file lz1500_chitiet_*.json mới (chưa có trong details_dom)
# -> chép vào data/raw/details_dom và chạy gop_du_lieu_1500.py. File STATUS -> báo và dừng.
export PYTHONIOENCODING=utf-8
DL="/c/Users/ADMIN/Downloads"
DST="/c/Users/Public/Documents/UIT/UIT/DS111/DoAn_DS111/data/raw/details_dom"
SCR="/c/Users/Public/Documents/UIT/UIT/DS111/DoAn_DS111/scraper"
while true; do
  for f in "$DL"/lz1500_chitiet_*.json; do
    [ -e "$f" ] || continue
    name=$(basename "$f")
    [ -e "$DST/$name" ] && continue
    sleep 3
    cp "$f" "$DST/$name"
    case "$name" in
      *STATUS*) echo "STATUS $name $(cat "$DST/$name")"; exit 0 ;;
      *) res=$(cd "$SCR" && python gop_du_lieu_1500.py 2>&1 | tail -3 | tr '\n' ' ')
         echo "MERGED $name :: $res" ;;
    esac
  done
  sleep 15
done
