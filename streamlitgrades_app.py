import streamlit as st

st.title("📚 Student Grade Calculator")

# Inputs
absences = st.number_input("Enter number of absences", min_value=0, step=1)
prelim_exam = st.number_input("Enter Prelim Exam Grade (0-100)", min_value=0.0, max_value=100.0)
quizzes = st.number_input("Enter Quizzes Grade (0-100)", min_value=0.0, max_value=100.0)
requirements = st.number_input("Enter Requirements Grade (0-100)", min_value=0.0, max_value=100.0)
recitation = st.number_input("Enter Recitation Grade (0-100)", min_value=0.0, max_value=100.0)

# Logic
if absences >= 4:
    st.error("❌ FAILED due to 4 or more absences.")
else:
    attendance = 100 - (absences * 10)
    class_standing = (0.4 * quizzes) + (0.3 * requirements) + (0.3 * recitation)
    prelim = round((0.6 * prelim_exam) + (0.1 * attendance) + (0.3 * class_standing), 2)

    def required(target):
        prelim_part = 0.2 * prelim
        return round((target - prelim_part) / 0.8, 2)

    st.success(f"✅ Prelim Grade: {prelim}")
    st.info(f"To PASS (75): Midterm ≈ {required(75)}, Final ≈ {required(75)}")
    st.info(f"To be DEAN'S LISTER (90): Midterm ≈ {required(90)}, Final ≈ {required(90)}")