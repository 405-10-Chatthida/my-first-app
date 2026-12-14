
import streamlit as st

st.markdown("# :red[🏋️ คำนวณค่าดัชนีมวลกาย BMI]")

st.write("กรอกข้อมูลน้ำหนักและส่วนสูงของคุณ เพื่อเช็กสุขภาพเบื้องต้น")

weight = st.number_input(
    "กรอกน้ำหนักของคุณ (กิโลกรัม):",
    min_value=1.0,
    value=55.0,
    format="%.2f"
)

height_cm = st.number_input(
    "กรอกส่วนสูงของคุณ (เซนติเมตร):",
    min_value=1.0,
    value=158.0,
    format="%.2f"
)

if st.button("คำนวณค่า BMI 📌"):
    height_m = height_cm / 100
    bmi = weight / (height_m ** 2)

    st.write("---")
    st.header(f"ค่า BMI ของคุณคือ: {bmi:.2f}")

    if bmi < 18.5:
        st.warning("⚠️ คุณมีน้ำหนักน้อยกว่าเกณฑ์ (ผอม)")

    elif 18.5 <= bmi < 23.0:
        st.success("🎉 คุณมีน้ำหนักอยู่ในเกณฑ์ปกติ (สุขภาพดี)")

    elif 23.0 <= bmi < 25.0:
        st.info("⚠️ คุณมีน้ำหนักในเกณฑ์เริ่มท้วม (ท้วม)")

    else:
        st.error("🚨 คุณมีน้ำหนักอยู่ในเกณฑ์อ้วน ควรระวังเรื่องสุขภาพและการออกกำลังกาย")

    st.divider()

    st.write("นางสาว ฉัตรธิดา ยศถานี เลขที่ 10 ม.4/5")
