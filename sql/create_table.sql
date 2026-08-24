-- 1. Ra lenh cho Workbench su dung database da tao truoc do
USE weather_aqi_db;

-- 2. Tao bang chua du lieu 
CREATE TABLE IF NOT EXISTS weather_data_history (
	timestamp DATETIME PRIMARY KEY,    -- Thời gian cào dữ liệu (làm khóa chính để không bị trùng lặp)
    temperature DECIMAL (4,2), -- Nhiệt độ (°C), ví dụ: 25.50 hoặc 14.20
    humidity INT, -- Độ ẩm (%), số nguyên từ 0 đến 100
    wind_speed DECIMAL(5,2), -- Tốc độ gió (m/s)
    pm25 DECIMAL (6,2) , -- Nồng độ bụi mịn PM2.5 (µg/m³)
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP -- Thời gian hệ thống tự ghi nhận khi insert vào DB
);