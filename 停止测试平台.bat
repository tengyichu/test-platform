@echo off
chcp 65001 >nul
echo 正在停止测试平台服务...
taskkill /F /IM streamlit.exe 2>nul
echo 服务已停止
pause
