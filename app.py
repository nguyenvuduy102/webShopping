import streamlit as st

# Cấu hình trang (luôn là lệnh đầu tiên)
st.set_page_config(
    page_title="Trang chủ - Trợ lý Du lịch",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ Chào mừng đến với Trợ lý Du lịch Thông minh")
st.subheader("Ứng dụng này sử dụng dữ liệu từ file `shops_north_data.csv` của bạn.")

st.markdown("""
Đây là trang web demo giúp bạn tìm kiếm cửa hàng từ dữ liệu có sẵn.

### Các tính năng chính:

* **Tìm kiếm:** Lọc cửa hàng dựa trên từ khóa đơn giản.
* **Hỗ trợ AI:** Dùng ngôn ngữ tự nhiên để tìm kiếm thông minh hơn.
* **Bản đồ:** Xem vị trí các cửa hàng trực quan.

**⬅️ Hãy chọn một trang từ thanh điều hướng bên trái để bắt đầu!**
""")
st.image("https://images.unsplash.com/photo-1528543606781-2f6e6857f318?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w1Nzg3Njh8MHwxfHNlYXJjaHwxfHx0cmF2ZWwlMjB2aWV0bmFtJTIwaGF0fGVufDB8fHx8MTcxMzgwMjAwMQ&ixlib=rb-4.0.3&q=80&w=1080",
         caption="Khám phá chuyến đi của bạn")