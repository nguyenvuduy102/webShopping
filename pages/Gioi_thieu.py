import streamlit as st

st.set_page_config(page_title="Giới thiệu", page_icon="ℹ️")

st.title("ℹ️ Giới thiệu")

st.markdown("""
Đây là một ứng dụng Streamlit demo được xây dựng để:

1.  Đọc và làm sạch file CSV (`shops_north_data.csv`).
2.  Tích hợp API của Google Gemini để thực hiện trích xuất từ khóa.
3.  Cung cấp hai chế độ tìm kiếm: đơn giản và thông minh (AI).
4.  Hiển thị kết quả trên bản đồ tương tác và bảng dữ liệu.

""")
st.balloons()