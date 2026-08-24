cd /d "%~dp0"
@echo off
:: 1. Di chuyển vào ổ đĩa D và thư mục dự án gốc
D:
cd "D:\Data\PROJECT 1.0 Weather Data Platform"

:: 2. Kích hoạt file cào dữ liệu thô (Chỉ rõ đường dẫn vào phòng src)
echo --------------------------------------------------
echo [STEP 1] Dang chay cao du lieu (Ingestion)...
python src/ingest.py

:: 3. Kích hoạt file làm sạch dữ liệu (Chỉ rõ đường dẫn vào phòng src)
echo --------------------------------------------------
echo [STEP 2] Dang chay lam sach du lieu (Transformation)...
python src/transform.py

echo --------------------------------------------------
echo [SUCCESS] Toan bo pipeline da chay xong!
pause





