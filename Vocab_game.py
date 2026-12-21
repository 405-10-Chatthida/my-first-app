import time
import streamlit as st


st.title("เกมเติมคำศัพท์จับเวลา")

# 1. กำหนดค่าเริ่มต้นใน session_state ถ้าไม่มี
if"ans1_val"not in st.session_state:
  st.session_state.ans1_val = ""
if"ans2_val"not in st.session_state:
  st.session_state.ans2_val = ""



# ฟังกั่นเคลียร์ค่าเมืื่อกดปุ่มเริ่มใหม่
def reset_game():
  st.session_state.ans1_val = "" # เคลียร์ค่าช่องข้อ
1
 st.session_state.ans2_val = "" # เคลียร์ค่าช่องข้อ
2
st.session_state.strat=time.time() # เริ่มเวลาใหม่
st.session_state.is_ended=False # ปิด Dialog

#--------------------------------------------
#ฟังก์ชั้่น Message Box (Dialog)
#--------------------------------------------
@st.dialog("สรุปผลการเล่นเกม")
def shoe_result_dialog(ans1, ans2, ans3, ans4, ans5, ans6, ans7, ans8, ans9, ans10):
  st.ballons()
  score = 0

u_ans1 = ans1.strip().lower()
u_ans2 = ans.straip().lower()
u_ans1 = ans1.strip().lower()
u_ans2 = ans.straip().lower()
u_ans1 = ans1.strip().lower()
u_ans2 = ans.straip().lower()
u_ans1 = ans1.strip().lower()
u_ans2 = ans.straip().lower()
u_ans1 = ans1.strip().lower()
u_ans2 = ans.straip().lower()


#ตรวจข้อ 1
if u_ans1 =="apple
:
  st.success(ข้อ 1:ถูกต้อง)
  score +=1
else:
  st.error(f"ข้อ 1: ยังไม่ถูกต้อง (คุณตอบ'{u_ans1}')")

#ตรวจข้อ 2
if u_ans2 == "fish":
  st.success(ข้อ 2:ถูกต้อง)
  score +=1
else:
  st.error(f"ข้อ 2: ยังไม่ถูกต้อง (คุณตอบ'{u_ans2}')")

#ตรวจข้อ 3
if u_ans3 == "🍌 Banana":
  st.success(ข้อ 3:ถูกต้อง)
  score +=1
else:
  st.error(f"ข้อ 3: ยังไม่ถูกต้อง (คุณตอบ'{u_ans3}')")

#ตรวจข้อ 4
if u_ans4 == "🥭 Mango ":
  st.success(ข้อ 4:ถูกต้อง)
  score +=1
else:
  st.error(f"ข้อ 4: ยังไม่ถูกต้อง (คุณตอบ'{u_ans4}')")

#ตรวจข้อ 5
if u_ans5 == "🍒 Cherry":
  st.success(ข้อ 5:ถูกต้อง)
  score +=1
else:
  st.error(f"ข้อ 5: ยังไม่ถูกต้อง (คุณตอบ'{u_ans5}')")

#ตรวจข้อ 6
if u_ans6 == "🥑 Avocado":
  st.success(ข้อ 6:ถูกต้อง)
  score +=1
else:
  st.error(f"ข้อ 6: ยังไม่ถูกต้อง (คุณตอบ'{u_ans6}')")

#ตรวจข้อ 7
if u_ans7 == "🍊 Orange":
  st.success(ข้อ 7:ถูกต้อง)
  score +=1
else:
  st.error(f"ข้อ 7: ยังไม่ถูกต้อง (คุณตอบ'{u_ans7}')")

#ตรวจข้อ 8
if u_ans8 == "🫐 Blueberry":
  st.success(ข้อ 8:ถูกต้อง)
  score +=1
else:
  st.error(f"ข้อ 8: ยังไม่ถูกต้อง (คุณตอบ'{u_ans8}')")

#ตรวจข้อ 9
if u_ans9 == "🍋 Lemon ":
  st.success(ข้อ 9:ถูกต้อง)
  score +=1
else:
  st.error(f"ข้อ 9: ยังไม่ถูกต้อง (คุณตอบ'{u_ans9}')")

#ตรวจข้อ 10
if u_ans10 == "🍉 Watermelon":
  st.success(ข้อ 10:ถูกต้อง)
  score +=1
else:
  st.error(f"ข้อ 10: ยังไม่ถูกต้อง (คุณตอบ'{u_ans10}')")

st.info(f" ได้คะแนนรวม:{score} คะแนน")
 if score ==10:
   st.success(You win)
 else:
   st.error(You lose)
