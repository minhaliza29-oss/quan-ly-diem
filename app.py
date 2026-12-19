import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu
data = {
    "Họ tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8, 9, 6, 10, 7, 5, 9, 7, 8, 10],
    "Giữa kỳ":    [7.5, 8, 6, 9, 7, 6, 8.5, 6.5, 7, 9],
    "Cuối kỳ":    [8, 8, 7, 9, 7.5, 5.5, 9, 7, 7.5, 9.5],}
df = pd.DataFrame(data)
df.index = range(1, len(df) + 1)
df.index.name = "STT"
df["Tổng kết"] = (0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]).round(2)

def xep_loai(d):
    if d >= 8.5: return "Giỏi"
    elif d >= 7.0: return "Khá"
    elif d >= 5.0: return "Trung bình"
    return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# Bảng điểm
st.subheader("Bảng điểm")
st.dataframe(df, use_container_width=True)

# Thống kê
st.subheader("Thống kê")
st.write(f"**Điểm trung bình lớp:** {df['Tổng kết'].mean():.2f}")
cao = df.loc[df["Tổng kết"].idxmax()]
thap = df.loc[df["Tổng kết"].idxmin()]
st.write(f"**Cao nhất:** {cao['Họ tên']} ({cao['Tổng kết']})")
st.write(f"**Thấp nhất:** {thap['Họ tên']} ({thap['Tổng kết']})")
st.write(f"**Số sinh viên đạt:** {(df['Tổng kết'] >= 5).sum()}")

# Chọn sinh viên
st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn sinh viên:", df["Họ tên"])
sv = df[df["Họ tên"] == ten].iloc[0]
st.write(f"Chuyên cần: {sv['Chuyên cần']}")
st.write(f"Giữa kỳ: {sv['Giữa kỳ']}")
st.write(f"Cuối kỳ: {sv['Cuối kỳ']}")
st.write(f"Tổng kết: {sv['Tổng kết']}")
st.write(f"Xếp loại: {sv['Xếp loại']}")

# Biểu đồ
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots()
ax.bar(df["Họ tên"], df["Tổng kết"], color="cornflowerblue")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Sinh viên")
ax.set_ylabel("Điểm")
ax.set_ylim(0, 10)
st.pyplot(fig)

# Chân trang
st.markdown("---")
st.caption("Người thực hiện: [Lâm Thị Tuyết Minh] - MSSV: [22]")
