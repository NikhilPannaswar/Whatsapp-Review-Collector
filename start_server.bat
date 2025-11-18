@echo off
cd /d "D:\VS Code program\whatsapp-review-collector\backend"
call "D:\VS Code program\whatsapp-review-collector\.venv\Scripts\activate.bat"
uvicorn main:app --reload