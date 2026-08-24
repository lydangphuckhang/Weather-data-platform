import streamlit as st  # thư viện để tạo giao diện web bằng Python
import pandas as pd    # thư viện để xử lý dữ liệu dạng bảng
from sqlalchemy import create_engine # thư viện kết nối cơ sở dữ liệu 

# 1. Cấu hình UI (user interface/giao diện người dùng) cơ bản

st.set_page_config(
    page_title= "Weather Data Platform",
    layout= "wide"
)

st.title("Weather & AQI Dashboard")
st.markdown("Data visualization interface from an automated Data Pipeline system.")

#2. Dùng hàm để kết nối SQL 
# Tạo cầu nối nữa Streamlit với database trong MySQL 

@st.cache_resource # Chỉ tạo kết noios đúng duy nhất 1 lần tránh sập Database

def init_connection():
    db_url= "mysql+pymysql://root:weather_secret_pass@127.0.0.1:3307/weather_aqi_db"
    engine= create_engine(db_url)
    return engine 

engine= init_connection()
# 3. Hàm để kéo dữ liệu từ bảng weather_data_cleaned về

@st.cache_data(ttl=600) # 600s=10sec để khớp với lịch chạy của AIRFLOWS cứ 10 phút Dashboard sẽ tự lấy giữ liệu mới 1 lần
def load_data():
    query= """
        SELECT timestamp, temperature, humidity, wind_speed, pm25
        FROM weather_data_cleaned
        ORDER BY timestamp DESC
        LIMIT 200
    """
    df= pd.read_sql(query, con=engine)
    df['timestamp']= pd.to_datetime(df['timestamp'])
    df = df.sort_values(by= 'timestamp', ascending=True)
    return df

# 4. Hiển thị dữ liệu trực tiếp lên giao diện
try: 
    df= load_data() 

    st.success("Dữ liệu đã được tải lên thành công!")

# ==========================================
    st.sidebar.header("Filter")
    
    # Tìm ngày cũ nhất và mới nhất có trong biến df
    min_date = df['timestamp'].min().date()
    max_date = df['timestamp'].max().date()
    
    # Vẽ ra cái Lịch (Date Input) trên Sidebar
    date_range = st.sidebar.date_input(
        "Chọn khoảng ngày muốn xem:",
        value=(min_date, max_date), # Mặc định là chọn từ đầu đến cuối
        min_value=min_date,
        max_value=max_date
    )
    
    # Xử lý Logic lọc Pandas (Chỉ lọc khi người dùng đã chọn đủ 2 ngày: ngày bắt đầu và kết thúc)
    if len(date_range) == 2:
        start_date, end_date = date_range
        
        # mask (mặt nạ) là điều kiện lọc: >= ngày bắt đầu VÀ <= ngày kết thúc
        mask = (df['timestamp'].dt.date >= start_date) & (df['timestamp'].dt.date <= end_date)
        filtered_df = df.loc[mask] # Áp dụng mặt nạ vào df gốc để tạo ra df mới
    else:
        filtered_df = df # Nếu chưa chọn đủ thì hiện tất cả
        
    
    # ==========================================
    # GIAO DIỆN BIỂU ĐỒ (Sử dụng filtered_df để vẽ)
    # ==========================================
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🌡️ Temperature Trends (°C)")
        st.line_chart(filtered_df, x='timestamp', y='temperature', color="#ffaa00")
        
        st.subheader("💧 Humidity Levels (%)")
        st.line_chart(filtered_df, x='timestamp', y='humidity', color="#00aaff")

    with col2:
        st.subheader("😷 PM2.5 Concentration")
        st.bar_chart(filtered_df, x='timestamp', y='pm25', color="#ff4b4b")
        
        st.subheader("🌬️ Wind Speed (m/s)")
        st.line_chart(filtered_df, x='timestamp', y='wind_speed', color="#2ca02c")
        
    # Tạo một hộp có thể đóng/mở chứa dữ liệu dạng bảng
    with st.expander("Click here to view detailed Raw Data"):
        display_df = df.rename(columns={
            'timestamp': 'Timestamp',
            'temperature': 'Temperature (°C)',
            'humidity': 'Humidity (%)',
            'wind_speed': 'Wind Speed (m/s)',
            'pm25': 'PM2.5 Concentration'
        })
        st.write(f"- Total records ready for visualization: {len(df)} rows.")
        st.subheader("Processesd Data Preview (Ascending time)")
        st.dataframe(display_df, hide_index=True, use_container_width=True) # lệnh Streamlit biến dataframe thành bảng trên web
    


except Exception as e:
    st.error(f"Lỗi kết nối hoặc truy vấn: {e}") 