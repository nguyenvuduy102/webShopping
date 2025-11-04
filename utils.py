# utils.py

import streamlit as st
import pandas as pd
import google.generativeai as genai

# --- CẤU HÌNH CHUNG ---

# Tên file dữ liệu SẠCH
CLEANED_DATA_FILE = 'cleaned_shops_data.csv'

# Các cột trong file CSV mà chúng ta muốn tìm kiếm
COLUMNS_TO_SEARCH = ['item_name', 'shop_name', 'city', 'address', 'category']

# --- HÀM 1: TẢI DỮ LIỆU ---
@st.cache_data 
def load_data():
    try:
        # Đảm bảo đọc file với encoding='utf-8' để tìm tiếng Việt
        df = pd.read_csv(CLEANED_DATA_FILE, encoding='utf-8') 
        
        for col in COLUMNS_TO_SEARCH:
            if col in df.columns:
                df[col] = df[col].astype(str)
        return df
    except FileNotFoundError:
        st.error(f"Lỗi: Không tìm thấy file '{CLEANED_DATA_FILE}'. "
                 f"Bạn đã chạy file 'clean_data.py' chưa?")
        return pd.DataFrame() 
    except Exception as e:
        st.error(f"Có lỗi khi tải dữ liệu: {e}")
        return pd.DataFrame()

# --- HÀM 2: CẤU HÌNH VÀ LẤY MODEL AI ---
@st.cache_resource 
def get_gemini_model():
    """
    Hàm này sử dụng 'gemini-1.0-pro', phiên bản ổn định nhất
    để tránh lỗi 404.
    """
    try:
        genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
        
        # SỬ DỤNG MODEL 'gemini-1.0-pro' ỔN ĐỊNH NHẤT
        return genai.GenerativeModel('gemini-1.0-pro') 
        
    except Exception as e:
        st.error("Lỗi cấu hình Google AI. Bạn đã thêm API Key vào '.streamlit/secrets.toml' chưa?")
        st.stop()

# --- HÀM 3: GỌI AI ĐỂ LẤY TỪ KHÓA ---
@st.cache_data 
def get_keywords_from_ai(query):
    model = get_gemini_model()
    
    prompt = f"""
    Nhiệm vụ của bạn là trích xuất các từ khóa chính (keywords) dùng để tìm kiếm
    từ câu truy vấn của người dùng.
    
    Hãy chỉ trả về các từ khóa, phân cách bằng dấu phẩy.
    Không thêm bất kỳ lời giải thích hay định dạng nào khác.
    Hãy tập trung vào các danh từ, tính từ, và địa điểm.
    
    Ví dụ 1:
    Query: hãy cho tôi các cửa hàng về bán đồ lưu niệm ở Hà Giang
    Response: đồ lưu niệm, cửa hàng, Hà Giang
    
    Ví dụ 2:
    Query: tìm quán ăn chay nào ngon và rẻ
    Response: quán ăn, chay, ngon, rẻ
    
    Ví dụ 3:
    Query: ở đâu bán quần áo?
    Response: quần áo
    
    ---
    Bây giờ, hãy xử lý câu truy vấn này:
    Query: {query}
    Response: 
    """
    
    try:
        response = model.generate_content(prompt)
        keywords_string = response.text.strip()
        keywords_list = [k.strip() for k in keywords_string.split(',') if k.strip()]
        
        if not keywords_list:
            return query.split() 
            
        return keywords_list
        
    except Exception as e:
        # Thông báo lỗi rõ ràng hơn
        st.error(f"Lỗi khi gọi API của AI: {e}")
        st.error("Vui lòng kiểm tra lại API Key và kết nối mạng. Model 'gemini-1.0-pro' đang được sử dụng.")
        return []