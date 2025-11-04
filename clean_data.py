import pandas as pd

INPUT_FILE = 'shops_north_data.csv'
OUTPUT_FILE = 'cleaned_shops_data.csv'

try:
    df = pd.read_csv(INPUT_FILE)
    print(f"Đã đọc file '{INPUT_FILE}', có {len(df)} dòng.")

    # 1. Chuyển đổi lat/lon sang dạng số
    # errors='coerce' sẽ biến các giá trị lỗi (ví dụ: chữ) thành NaN
    df['lat'] = pd.to_numeric(df['lat'], errors='coerce')
    df['lon'] = pd.to_numeric(df['lon'], errors='coerce')
    
    # 2. Xóa các dòng có lat hoặc lon bị lỗi (NaN)
    initial_rows = len(df)
    df.dropna(subset=['lat', 'lon'], inplace=True)
    final_rows = len(df)
    
    print(f"Đã loại bỏ {initial_rows - final_rows} dòng có tọa độ (lat/lon) lỗi.")

    # 3. Lưu file đã làm sạch
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"Đã lưu dữ liệu sạch vào file '{OUTPUT_FILE}' với {final_rows} dòng.")

except FileNotFoundError:
    print(f"Lỗi: Không tìm thấy file '{INPUT_FILE}'. Hãy đảm bảo file này ở cùng thư mục.")
except Exception as e:
    print(f"Đã xảy ra lỗi: {e}")