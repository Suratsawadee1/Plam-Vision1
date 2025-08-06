import streamlit as st
from PIL import Image
import numpy as np
import random

# AI for Thai Super Resolution
from aiforthai.super_resolution import super_resolution

# ตั้งค่าเว็บเพจ
st.set_page_config(page_title="ตาชั่ง AI ปาล์ม", page_icon="🌴", layout="centered")

st.title("🌴 ตาชั่ง AI ปาล์ม")
st.subheader("แค่ถ่ายภาพทะลายปาล์ม แล้วดูน้ำหนักและรายได้ที่คุณจะได้!")

st.markdown("---")

# ส่วนอัปโหลดภาพและราคาตลาด
uploaded_file = st.file_uploader("📷 อัปโหลดภาพทะลายปาล์ม", type=["jpg", "jpeg", "png"])
market_price = st.number_input("💰 ราคาตลาด (บาท/กก.)", min_value=0.0, step=0.1, value=6.0)

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="📸 ภาพต้นฉบับ", use_column_width=True)

    st.markdown("🧠 กำลังเพิ่มความละเอียดภาพด้วย AI for Thai...")
    try:
        sr_image = super_resolution(image)
        st.image(sr_image, caption="🔎 ภาพหลังเพิ่มความละเอียด", use_column_width=True)
    except Exception as e:
        st.error(f"ไม่สามารถเพิ่มความละเอียดภาพได้: {e}")
        sr_image = image  # fallback

    # ประเมินน้ำหนักและรายได้ (ยังจำลอง)
    st.markdown("🔍 *กำลังวิเคราะห์...* (ข้อมูลเบื้องต้น จำลอง AI ประเมินน้ำหนัก)")
    
    estimated_weight = round(random.uniform(10, 30), 2)  # หน่วย: กิโลกรัม
    estimated_price = round(estimated_weight * market_price, 2)

    st.success(f"📦 น้ำหนักที่ประเมินได้: *{estimated_weight} กิโลกรัม*")
    st.info(f"💸 รายได้คาดการณ์: *{estimated_price} บาท*")

    st.markdown("---")
    st.caption("⚠️ หมายเหตุ: ระบบยังอยู่ระหว่างการพัฒนา ข้อมูลน้ำหนักเป็นการจำลองเท่านั้น")
else:
    st.warning("กรุณาอัปโหลดภาพทะลายปาล์มเพื่อเริ่มการวิเคราะห์")