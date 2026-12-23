import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. CẤU HÌNH TRANG WEB
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

# 2. TẠO DỮ LIỆU SINH VIÊN
data = {
    "Họ tên": [
        "Nguyễn Văn An",
        "Trần Thị Bình",
        "Ngô Quốc Sang",
        "Nguyễn Như Ý",
        "Hoàng Thu Hà",
        "Võ Thanh Lan",
        "Đặng Anh Tài",
        "Bùi Hoàng Nam",
        "Đỗ Minh Phúc",
        "Nguyễn Thu Trang"
    ],
    "Chuyên cần": [9, 8, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giữa kỳ": [8, 7, 8, 9, 7, 6, 9, 8, 7, 9],
    "Cuối kỳ": [9, 8, 9, 8, 8, 7, 9, 8, 9, 10]
}

df = pd.DataFrame(data)

# 3. TÍNH ĐIỂM TỔNG KẾT
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"]
    + 0.3 * df["Giữa kỳ"]
    + 0.5 * df["Cuối kỳ"]
)

# 4. XẾP LOẠI SINH VIÊN
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 5. TIÊU ĐỀ WEB APP
st.title("📚 QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý và thống kê điểm học tập sinh viên.")

st.divider()

# 6. HIỂN THỊ BẢNG ĐIỂM
st.subheader("📋 Bảng điểm sinh viên")
st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

# 7. THỐNG KÊ KẾT QUẢ
diem_tb = df["Tổng kết"].mean()
sv_cao_nhat = df.loc[df["Tổng kết"].idxmax()]
sv_thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_dat = (df["Tổng kết"] >= 5).sum()

st.subheader("📊 Thống kê kết quả học tập")

c1, c2, c3 = st.columns(3)

c1.metric("Điểm trung bình", f"{diem_tb:.2f}")
c2.metric("Số sinh viên đạt", f"{so_dat}/10")
c3.metric("Tổng số sinh viên", len(df))

c4, c5 = st.columns(2)

c4.success(
    f"Sinh viên cao nhất: {sv_cao_nhat['Họ tên']} "
    f"({sv_cao_nhat['Tổng kết']:.1f} điểm)"
)

c5.info(
    f"Sinh viên thấp nhất: {sv_thap_nhat['Họ tên']} "
    f"({sv_thap_nhat['Tổng kết']:.1f} điểm)"
)

st.divider()

# 8. CHỌN SINH VIÊN
st.subheader("🔎 Tra cứu điểm sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Họ tên"]
)

sv = df[df["Họ tên"] == ten_sv].iloc[0]

st.write(f"### Kết quả học tập: {ten_sv}")

a, b, c = st.columns(3)

a.metric("Chuyên cần", sv["Chuyên cần"])
b.metric("Giữa kỳ", sv["Giữa kỳ"])
c.metric("Cuối kỳ", sv["Cuối kỳ"])

d, e = st.columns(2)

d.metric("Điểm tổng kết", f"{sv['Tổng kết']:.1f}")
e.metric("Xếp loại", sv["Xếp loại"])

st.divider()

# 9. BIỂU ĐỒ ĐIỂM TỔNG KẾT
st.subheader("📈 Biểu đồ điểm tổng kết của 10 sinh viên")

fig, ax = plt.subplots(figsize=(11, 5))

ax.barh(df["Họ tên"], df["Tổng kết"])
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)

plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# 10. THÔNG TIN NGƯỜI TẠO
st.divider()

st.caption("Người tạo ứng dụng: [Ngô Phương Vy] - MSSV: [082308008572]")
