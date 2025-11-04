# pages/Tim_kiem.py
# (Cũng được nâng cấp để click xem chi tiết)

import streamlit as st
import pandas as pd
from utils import load_data, COLUMNS_TO_SEARCH

st.title("🔎 Tìm kiếm đơn giản")
st.write("Tìm kiếm chính xác từ khóa trong các cột: `item_name`, `shop_name`, `city`, `address`, `category`.")

# 1. Khởi tạo session_state
if 'selected_shop_index_simple' not in st.session_state:
    st.session_state.selected_shop_index_simple = None

# 2. Tải dữ liệu
df = load_data()
if df.empty:
    st.stop()

# 3. Ô nhập liệu
search_query = st.text_input("Nhập từ khóa (ví dụ: phở, hà giang, clothes)...")

# --- LOGIC CHÍNH ---

# TRƯỜNG HỢP 1: ĐÃ CHỌN CỬA HÀNG
if st.session_state.selected_shop_index_simple is not None:
    
    st.header("Chi tiết cửa hàng")
    
    try:
        shop = df.loc[st.session_state.selected_shop_index_simple]
        
        st.subheader(shop.get('shop_name', 'Không có tên'))
        st.markdown(f"**Loại:** {shop.get('category', 'N/A')}")
        st.markdown(f"**Địa chỉ:** {shop.get('address', 'N/A')}")
        st.markdown(f"**Thành phố:** {shop.get('city', 'N/A')}")
        st.markdown(f"**Sản phẩm:** {shop.get('item_name', 'N/A')}")
        st.markdown(f"**Chất liệu:** {shop.get('material', 'N/A')}")
        st.markdown(f"**Giá:** {shop.get('price', 'N/A')}")
        
        st.map(shop.to_frame().T)

        if st.button("⬅️ Quay lại danh sách tìm kiếm"):
            st.session_state.selected_shop_index_simple = None
            st.rerun()

    except KeyError:
        st.error("Lỗi, không tìm thấy cửa hàng. Đang tải lại danh sách...")
        st.session_state.selected_shop_index_simple = None
        st.rerun()

# TRƯỜNG HỢP 2: CHƯA CHỌN (HIỂN THỊ DANH SÁCH)
else:
    if search_query:
        mask = pd.Series([False] * len(df))
        for col in COLUMNS_TO_SEARCH:
            mask = mask | df[col].str.contains(search_query, case=False, na=False)
        
        df_filtered = df[mask]
        
        st.header(f"Tìm thấy {len(df_filtered)} kết quả cho '{search_query}'")
        
        if df_filtered.empty:
            st.warning("Không tìm thấy kết quả nào.")
        else:
            st.subheader("🗺️ Bản đồ")
            st.map(df_filtered)
            
            st.subheader("📝 Danh sách chi tiết (Click để xem)")
            
            for index, row in df_filtered.iterrows():
                col1, col2 = st.columns([0.8, 0.2])
                with col1:
                    st.markdown(f"**{row['shop_name']}**")
                    st.caption(f"Loại: {row['category']} | {row['city']}")
                with col2:
                    if st.button("Chi tiết", key=f"shop_simple_{index}"):
                        st.session_state.selected_shop_index_simple = index
                        st.rerun()
                st.divider()
    else:
        st.info("Nhập từ khóa ở trên để bắt đầu tìm kiếm.")