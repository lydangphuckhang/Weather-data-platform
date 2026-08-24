from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

# Cấu hình các thông số mặc định cho toàn bộ Task
default_args = {
    'owner': 'khang_ly',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

# Định nghĩa DAG
with DAG(
    'weather_data_pipeline',
    default_args=default_args,
    description='Pipeline tự động cào và xử lý dữ liệu thời tiết mỗi 10 phút',
    schedule_interval='*/10 * * * *',  # Cú pháp Cron chạy mỗi 10 phút
    start_date=datetime(2026, 1, 1),    # Ngày bắt đầu mang tính thủ tục
    catchup=False,                      # Không chạy bù các mốc lịch sử trong quá khứ
) as dag:

# Task 1: Chạy file ingest.py bằng lệnh Python
    run_ingest = BashOperator(
        task_id='run_ingest_script',
        bash_command='python /opt/airflow/src/weather_platform/data/ingest.py', # Đã sửa đường dẫn
    )

    # Task 2: Chạy file transform.py sau khi Task 1 hoàn thành
    run_transform = BashOperator(
        task_id='run_transform_script',
        bash_command='python /opt/airflow/src/weather_platform/data/transform.py', # Đã sửa đường dẫn
    )
    # Thiết lập thứ tự chạy: Ingest chạy trước, xong mới tới Transform
    run_ingest >> run_transform