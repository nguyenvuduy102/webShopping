# pages/Ho_tro_AI.py
# (Đã nâng cấp để có thể click xem chi tiết)

import streamlit as st
import pandas as pd
from utils import load_data, get_vietnamese_stopwords, extract_keywords_offline, COLUMNS_TO_SEARCH

st.title("🤖 Tìm kiếm thông minh (Bản Offline)")
st.write("Hãy mô tả thứ bạn muốn tìm bằng ngôn ngữ tự nhiên.")

# 1. Khởi tạo 'session_state' để lưu cửa hàng được chọn
if 'selected_shop_index' not in st.session_state:
    st.session_state.selected_shop_index = None

# 2. Tải dữ liệu và stop words
df = load_data()
vietnamese_stop_words = get_vietnamese_stopwords() 

if df.empty:
    st.stop()

# 3. Ô nhập liệu (luôn hiển thị)
search_query = st.text_input("Bạn muốn tìm gì?", 
                             placeholder="ví dụ: tìm cửa hàng bán quần áo ở Hà Giang")

# --- LOGIC CHÍNH: HIỂN THỊ CHI TIẾT HAY HIỂN THỊ DANH SÁCH ---

# TRƯỜNG HỢP 1: NẾU NGƯỜI DÙNG ĐÃ CHỌN MỘT CỬA HÀNG (để xem chi tiết)
if st.session_state.selected_shop_index is not None:
    
    st.header("Chi tiết cửa hàng")
    
    try:
        # Lấy thông tin chi tiết của cửa hàng từ DataFrame gốc
        shop = df.loc[st.session_state.selected_shop_index]
        
        # Hiển thị thông tin
        st.subheader(shop.get('shop_name', 'Không có tên'))
        st.markdown(f"**Loại:** {shop.get('category', 'N/A')}")
        st.markdown(f"**Địa chỉ:** {shop.get('address', 'N/A')}")
        st.markdown(f"**Thành phố:** {shop.get('city', 'N/A')}")
        
        # Hiển thị các thông tin khác (nếu có)
        st.markdown(f"**Sản phẩm:** {shop.get('item_name', 'N/A')}")
        st.markdown(f"**Chất liệu:** {shop.get('material', 'N/A')}")
        st.markdown(f"**Giá:** {shop.get('price', 'N/A')}")

        # Hiển thị bản đồ cho CHỈ một cửa hàng này
        # (cần chuyển 'shop' (một Series) thành DataFrame 1 dòng)
        st.map(shop.to_frame().T)

        # Nút để quay lại danh sách
        if st.button("⬅️ Quay lại danh sách tìm kiếm"):
            st.session_state.selected_shop_index = None
            st.rerun() # Chạy lại trang để hiển thị danh sách

    except KeyError:
        # Xử lý nếu có lỗi (ví dụ: dữ liệu bị thay đổi)
        st.error("Lỗi, không tìm thấy cửa hàng. Đang tải lại danh sách...")
        st.session_state.selected_shop_index = None
        st.rerun()

# TRƯỜNG HỢP 2: NẾU CHƯA CHỌN CỬA HÀNG NÀO (hiển thị danh sách tìm kiếm)
else:
    if search_query:
        # ... (Phần code tìm kiếm của bạn giữ nguyên) ...
        with st.spinner('Đang phân tích từ khóa...'):
            keywords = extract_keywords_offline(search_query, vietnamese_stop_words)
        
        if not keywords:
            st.warning("Không thể trích xuất từ khóa. Vui lòng thử một câu khác.")
        else:
            st.success(f"**Đang tìm với các từ khóa:** `{', '.join(keywords)}`")
            
            mask = pd.Series([False] * len(df))
            for col in COLUMNS_TO_SEARCH:
                for keyword in keywords:
                    mask = mask | df[col].str.contains(keyword, case=False, na=False)
            
            df_filtered = df[mask]
            
            st.header(f"Tìm thấy {len(df_filtered)} kết quả phù hợp")

            if df_filtered.empty:
                st.warning("Không tìm thấy cửa hàng nào phù hợp với mô tả của bạn.")
            else:
                st.subheader("🗺️ Bản đồ vị trí (tất cả kết quả)")
                st.map(df_filtered)
                
                st.subheader("📝 Danh sách chi tiết (Click để xem)")
                
                # THAY THẾ st.dataframe BẰNG VÒNG LẶP VÀ NÚT BẤM
                for index, row in df_filtered.iterrows():
                    col1, col2 = st.columns([0.8, 0.2]) # Chia cột 80% cho tên, 20% cho nút
                    
                    with col1:
                        st.markdown(f"**{row['shop_name']}**")
                        st.caption(f"Loại: {row['category']} | {row['city']}")
                    
                    with col2:
                        # Tạo nút "Xem chi tiết"
                        # 'key' là bắt buộc để mỗi nút là duy nhất
                        if st.button("Chi tiết", key=f"shop_{index}"):
                            # Khi bấm nút, lưu index của hàng này vào state
                            st.session_state.selected_shop_index = index
                            st.rerun() # Chạy lại trang ngay lập tức
                    
                    st.divider() # Thêm đường kẻ ngang cho đẹp

    else:
        st.info("Hãy nhập mô tả vào ô tìm kiếm ở trên.")