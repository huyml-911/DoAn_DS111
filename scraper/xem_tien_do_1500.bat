@echo off
REM Cua so theo doi tien do dot mo rong 1550 dong, tu lam moi moi 30 giay. Dong cua so de thoat.
title Tien do cao Lazada - dot 1550
chcp 65001 >nul
:loop
cls
python "%~dp0tien_do_1500.py"
echo.
echo Tu lam moi moi 10 giay - dong cua so de thoat
timeout /t 10 /nobreak >nul
goto loop
