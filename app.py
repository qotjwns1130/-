import streamlit as st

st.set_page_config(page_title="성적·지출 계산기 - 성적 파트", layout="centered")
st.title("🎓 성적 계산기")
st.caption("과목별 학점·평점 계산 및 목표 평점 시뮬레이션")

# 등급별 평점표 (4.5 만점 기준)
GRADE_MAP = {
    "A+": 4.5,
    "A0": 4.0,
    "B+": 3.5,
    "B0": 3.0,
    "C+": 2.5,
    "C0": 2.0,
    "D+": 1.5,
    "D0": 1.0,
    "F": 0.0,
}

st.subheader("1. 이번 학기 성적 입력")
num_subjects = st.number_input("과목 수", min_value=1, max_value=15, value=3, step=1)

total_credits = 0
total_points = 0.0

for i in range(int(num_subjects)):
    col1, col2, col3 = st.columns([3, 1.5, 1.5])
    with col1:
        st.text_input(f"과목명 {i + 1}", value=f"과목 {i + 1}", key=f"subj_{i}")
    with col2:
        credit = st.selectbox("학점", options=[1, 2, 3], index=2, key=f"credit_{i}")
    with col3:
        grade = st.selectbox("등급", options=list(GRADE_MAP.keys()), index=1, key=f"grade_{i}")

    total_credits += credit
    total_points += credit * GRADE_MAP[grade]

gpa = total_points / total_credits if total_credits > 0 else 0.0

st.divider()
c1, c2, c3 = st.columns(3)
c1.metric("이수 학점", f"{total_credits}학점")
c2.metric("취득 평점", f"{gpa:.2f} / 4.5")
c3.metric("총점(학점×평점)", f"{total_points:.1f}")

# 새 기능: 목표 평점 달성 시뮬레이터
st.subheader("2. 목표 평점 시뮬레이터")
target_gpa = st.slider("목표 평균 평점", min_value=2.0, max_value=4.5, value=4.0, step=0.05)
next_credits = st.number_input("다음 학기 수강 예정 학점", min_value=1, max_value=24, value=15, step=1)

required_gpa = ((target_gpa * (total_credits + next_credits)) - total_points) / next_credits

if required_gpa > 4.5:
    st.warning(f"목표 {target_gpa:.2f} 달성을 위해 다음 학기에 {required_gpa:.2f} 평점이 필요해요 (4.5 만점 초과).")
elif required_gpa <= 0:
    st.success(f"이미 목표 {target_gpa:.2f} 기준을 충족했어요! 다음 학기 0.0 이상이면 유지됩니다.")
else:
    st.info(f"목표 {target_gpa:.2f}를 맞추려면 다음 학기에 **{required_gpa:.2f}** 이상을 받아야 해요.")