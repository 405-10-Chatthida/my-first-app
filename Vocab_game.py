
import time
import streamlit as st

st.title("⏱️ เกมเติมคำศัพท์จับเวลา")

if "ans1_val" not in st.session_state:
    st.session_state.ans1_val = ""
if "ans2_val" not in st.session_state:
    st.session_state.ans2_val = ""
if "ans3_val" not in st.session_state:
    st.session_state.ans3_val = ""
if "ans4_val" not in st.session_state:
    st.session_state.ans4_val = ""
if "ans5_val" not in st.session_state:
    st.session_state.ans5_val = ""
if "ans6_val" not in st.session_state:
    st.session_state.ans6_val = ""
if "ans7_val" not in st.session_state:
    st.session_state.ans7_val = ""
if "ans8_val" not in st.session_state:
    st.session_state.ans8_val = ""
if "ans9_val" not in st.session_state:
    st.session_state.ans9_val = ""
if "ans10_val" not in st.session_state:
    st.session_state.ans10_val = ""

def reset_game():
    st.session_state.ans1_val = ""
    st.session_state.ans2_val = ""
    st.session_state.ans3_val = ""
    st.session_state.ans4_val = ""
    st.session_state.ans5_val = ""
    st.session_state.ans6_val = ""
    st.session_state.ans7_val = ""
    st.session_state.ans8_val = ""
    st.session_state.ans9_val = ""
    st.session_state.ans10_val = ""
    st.session_state.start = time.time()
    st.session_state.is_ended = False

@st.dialog("📊 สรุปผลการเล่นเกม")
def show_result_dialog(ans1, ans2, ans3, ans4, ans5, ans6, ans7, ans8, ans9, ans10):
    st.balloons()
    score = 0

    u_ans1 = ans1.strip().lower()
    u_ans2 = ans2.strip().lower()
    u_ans3 = ans3.strip().lower()
    u_ans4 = ans4.strip().lower()
    u_ans5 = ans5.strip().lower()
    u_ans6 = ans6.strip().lower()
    u_ans7 = ans7.strip().lower()
    u_ans8 = ans8.strip().lower()
    u_ans9 = ans9.strip().lower()
    u_ans10 = ans10.strip().lower()

    if u_ans1 == "apple":
        st.success("✅ ข้อ 1: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 1: ยังไม่ถูกต้อง (คุณตอบ '{u_ans1}')")

    if u_ans2 == "fish":
        st.success("✅ ข้อ 2: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 2: ยังไม่ถูกต้อง (คุณตอบ '{u_ans2}')")

    if u_ans3 == "banana":
        st.success("✅ ข้อ 3: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 3: ยังไม่ถูกต้อง (คุณตอบ '{u_ans3}')")

    if u_ans4 == "mango":
        st.success("✅ ข้อ 4: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 4: ยังไม่ถูกต้อง (คุณตอบ '{u_ans4}')")

    if u_ans5 == "cherry":
        st.success("✅ ข้อ 5: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 5: ยังไม่ถูกต้อง (คุณตอบ '{u_ans5}')")

    if u_ans6 == "avocado":
        st.success("✅ ข้อ 6: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 6: ยังไม่ถูกต้อง (คุณตอบ '{u_ans6}')")

    if u_ans7 == "orange":
        st.success("✅ ข้อ 7: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 7: ยังไม่ถูกต้อง (คุณตอบ '{u_ans7}')")

    if u_ans8 == "blueberry":
        st.success("✅ ข้อ 8: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 8: ยังไม่ถูกต้อง (คุณตอบ '{u_ans8}')")

    if u_ans9 == "lemon":
        st.success("✅ ข้อ 9: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 9: ยังไม่ถูกต้อง (คุณตอบ '{u_ans9}')")

    if u_ans10 == "watermelon":
        st.success("✅ ข้อ 10: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 10: ยังไม่ถูกต้อง (คุณตอบ '{u_ans10}')")

    st.info(f"🏆 ได้คะแนนรวม: {score} คะแนน จาก 10 คะแนน")

    if score == 10:
        st.success("🎉 You win!")
    else:
        st.error("💀 You lose!")

    if st.button("🔄 เล่นอีกครั้ง"):
        reset_game()
        st.rerun()


st.button("🎮 เริ่มเล่นเกม", on_click=reset_game)

if "start" in st.session_state and not st.session_state.get("is_ended", False):

    time_left = int(30 - (time.time() - st.session_state.start))

    if time_left > 0:
        st.info(f"⏳ เวลาที่เหลือ: {time_left} วินาที")

        st.divider()

        ans1 = st.text_input(
            "ข้อ 1: An `a__le` a day keeps the doctor away. 🍎",
            key="ans1_val"
        )

        ans2 = st.text_input(
            "ข้อ 2: Cats love to eat `f__h`. 🐟",
            key="ans2_val"
        )

        ans3 = st.text_input(
            "ข้อ 3: 🍌 Banana",
            key="ans3_val"
        )

        ans4 = st.text_input(
            "ข้อ 4: 🥭 Mango",
            key="ans4_val"
        )

        ans5 = st.text_input(
            "ข้อ 5: 🍒 Cherry",
            key="ans5_val"
        )

        ans6 = st.text_input(
            "ข้อ 6: 🥑 Avocado",
            key="ans6_val"
        )

        ans7 = st.text_input(
            "ข้อ 7: 🍊 Orange",
            key="ans7_val"
        )

        ans8 = st.text_input(
            "ข้อ 8: 🫐 Blueberry",
            key="ans8_val"
        )

        ans9 = st.text_input(
            "ข้อ 9: 🍋 Lemon",
            key="ans9_val"
        )

        ans10 = st.text_input(
            "ข้อ 10: 🍉 Watermelon",
            key="ans10_val"
        )

        st.divider()

        if st.button("📩 ส่งคำตอบ"):
            st.session_state.is_ended = True
            st.rerun()

        time.sleep(1)
        st.rerun()

    else:
        st.session_state.is_ended = True
        st.rerun()

if st.session_state.get("is_ended", False):
    show_result_dialog(
        st.session_state.ans1_val,
        st.session_state.ans2_val,
        st.session_state.ans3_val,
        st.session_state.ans4_val,
        st.session_state.ans5_val,
        st.session_state.ans6_val,
        st.session_state.ans7_val,
        st.session_state.ans8_val,
        st.session_state.ans9_val,
        st.session_state.ans10_val
    )

st.divider()
st.write("นางสาวฉัตรธิดา ยศถานี เลขที่ 10 ม.4/5")
