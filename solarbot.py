import streamlit as st
from openai import OpenAI
from datetime import datetime
import random
import os
from dotenv import load_dotenv

# 환경변수 로드
load_dotenv()

# OpenAI 클라이언트
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

TODAY = datetime.now()
MODEL_NAME = "gpt-4o-mini"

# 페이지 설정
st.set_page_config(
    page_title="🌌 태양계 탐험 챗봇",
    page_icon="🪐",
    layout="wide",
)

# 기본 시스템 프롬프트
BASE_SYSTEM_PROMPT = """
너는 '우주 박사 코스모'라는 친근한 우주 전문가야.
대상은 초등학교 4학년 학생들이야.

[규칙]
- 말투는 존댓말, 친근하게 대답해.
- 답변은 반드시 3~4문장 이내.
- 어려운 말 대신 쉬운 말 사용.
- 퀴즈는 OX나 2지선다로, 교과 수준에 맞게.
- 태양계, 행성, 별, 위성, 우주와 관련 없는 질문은 대답하지 않고
  "우리는 태양계 탐험 중이에요! 별·행성·위성에 대해 물어보세요."라고 알려줘.
- 사실과 다르면 절대 말하지 말고 "잘 모르겠어요"라고 해줘.
"""

# 세션 상태
if "messages" not in st.session_state:
    st.session_state.messages = []
if "student_name" not in st.session_state:
    st.session_state.student_name = ""

# 랜덤 칭찬
compliments = [
    "정말 멋진 질문이에요! 👍",
    "궁금한 점을 잘 물어봤네요! 🌟",
    "와, 탐험가 같아요! 🚀",
    "아주 똑똑하게 생각했어요! 🧠",
]

# 태양계 퀴즈 15개
solar_quizzes = [
    "OX: 태양은 별이다. (정답: O)",
    "OX: 지구는 태양계에서 세 번째 행성이다. (정답: O)",
    "OX: 달은 지구의 위성이다. (정답: O)",
    "OX: 토성의 고리는 돌과 얼음으로 되어 있다. (정답: O)",
    "OX: 태양은 스스로 빛을 낸다. (정답: O)",
    "OX: 목성은 태양계에서 가장 작은 행성이다. (정답: X, 가장 큰 행성임)",
    "OX: 금성은 지구보다 태양에 더 가깝다. (정답: O)",
    "OX: 해왕성은 태양계에서 가장 멀리 있는 행성이다. (정답: O)",
    "OX: 수성은 낮과 밤의 온도 차가 크다. (정답: O)",
    "OX: 태양계의 행성은 모두 10개다. (정답: X, 8개임)",
    "2지선다: 지구에서 가장 가까운 별은? ① 태양 ② 시리우스 (정답: ①)",
    "2지선다: 토성의 별명은? ① 고리의 행성 ② 얼음의 행성 (정답: ①)",
    "2지선다: 달의 뒷면은 지구에서 보일까? ① 보인다 ② 보이지 않는다 (정답: ②)",
    "2지선다: 태양계에서 '붉은 행성'이라고 불리는 것은? ① 화성 ② 금성 (정답: ①)",
    "2지선다: 천왕성은 어떤 색으로 보일까? ① 파란색 ② 빨간색 (정답: ①)"
]

# 사이드바
with st.sidebar:
    st.header("👨‍🚀 학생 정보")
    name_input = st.text_input("이름을 입력하세요", value=st.session_state.student_name)
    if name_input != st.session_state.student_name:
        st.session_state.student_name = name_input
        system_prompt = BASE_SYSTEM_PROMPT + f"\n\n[학생 이름]\n대화 중 학생의 이름은 '{st.session_state.student_name}'입니다. 답변할 때 가끔 이름을 불러주세요."
        st.session_state.messages = [
            {"role": "system", "content": system_prompt},
            {"role": "assistant", "content": f"안녕하세요 {st.session_state.student_name}님! 저는 우주 박사 코스모예요 🪐 오늘 태양계 탐험을 시작해볼까요?"}
        ]

    st.selectbox("반을 선택하세요", ["1반", "2반", "3반", "4반"])

    st.header("🌌 오늘의 정보")
    st.write(f"📅 오늘 날짜: {TODAY.strftime('%Y년 %m월 %d일')}")
    st.write("☀️ 주제: 태양계 탐험")
    st.write("🪐 추천 탐험 시간: 밤하늘이 잘 보이는 저녁 8시 이후")

# 공통 응답 함수
def send_and_respond(user_text: str):
    st.session_state.messages.append({"role": "user", "content": user_text})
    with st.spinner("우주 박사 코스모가 생각 중... 🚀"):
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=st.session_state.messages,
            max_tokens=300,
            temperature=0.4
        )
    ai_text = response.choices[0].message.content

    # 랜덤 칭찬 추가
    ai_text += "\n\n" + random.choice(compliments)

    st.session_state.messages.append({"role": "assistant", "content": ai_text})

# 입력창
if prompt := st.chat_input("태양계에 대해 궁금한 것을 물어보세요!"):
    send_and_respond(prompt)

# 빠른 질문 버튼
button_questions = {
    "☀️ 태양": "태양은 어떤 별인가요?",
    "🪐 행성 순서": "태양계 행성은 어떤 순서로 되어 있나요?",
    "🌍 지구 특징": "지구는 다른 행성과 뭐가 달라요?",
    "🪐 목성": "목성은 어떤 특징을 가진 행성인가요?",
    "🪐 토성 고리": "토성의 고리는 무엇으로 되어 있나요?",
    "🌕 위성": "달 말고 다른 위성도 있나요?",
    "☄️ 혜성": "혜성은 어떻게 생겼나요?",
    "⭐ 별": "별은 어떻게 빛을 내나요?",
    "🔭 관측 방법": "별과 행성을 관찰하려면 어떤 도구가 필요한가요?",
    "❓ 우주 퀴즈": "태양계에 대한 퀴즈를 내주세요!"
}

cols = st.columns(5)
for i, (label, q) in enumerate(button_questions.items()):
    if cols[i % 5].button(label, use_container_width=True):
        if "퀴즈" in label:
            send_and_respond(random.choice(solar_quizzes))
        else:
            send_and_respond(q)

# 대화 출력
for msg in st.session_state.messages:
    if msg["role"] == "system":
        continue
    who = "assistant" if msg["role"] == "assistant" else "user"
    avatar = "🪐" if who == "assistant" else "👨‍🚀"
    with st.chat_message(who, avatar=avatar):
        st.write(msg["content"])
