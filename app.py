import streamlit as st
import time

# -----------------------------
# CONFIG
# -----------------------------
TOTAL_TIME = 60 * 60  # 60 minutes

# -----------------------------
# SAMPLE QUESTIONS
# -----------------------------
questions = [
    {
        "type": "passage",
        "section": "English",
        "passage": """Swami Vivekananda is one of the greatest monks of India and the founder of Ramakrishna Mission. He
            is considered an important figure in introducing Yoga and Vedanta in America and Europe and in bringing
            Hinduism to the status of a world religion towards the end of the 19th Century.
            Vivekananda was born as Narendranath Dutta to Visvanath Dutta and Bhubaneshwari Devi on 12 January 1863
            in Kolkata. He completed his primary education from Sri Eswar Chandra Vidya Sagar. He completed his
            secondary education of three years in just one year and graduated with distinction. He joined college at the age of
            16 years and studied philosophy and logic. In 1880 Vivekananda joined the Arts faculty of Presidency College
            and studied English, Mathematics, History, Psychology, Philosophy and Logic for his graduation. He had a good
            voice and had a keen interest in music and drawing. He was bold and good looking as well. His mastery over the
            English language helped him to be an eloquent orator.
            Since childhood, Vivekananda was inclined towards spiritualism. He went to Dakshineswar Kali temple to meet
            Sri Ramakrishna Paramhansa to find out whether God really existed or not. Once, Naren, as he was popularly
            known, sang some devotional songs at the request of Sri Ramakrishna. The saint, on hearing his songs, went into
            trance where he was able to meet god. Vivekananda was greatly inspired by Sri Ramakrishna and became his
            follower. After the demise of his father, Vivekananda took up a teacher's job to support his family. Sri
            Ramakrishna continued to be in touch with Vivekananda and endowed him with all his spiritual powers and
            made him his successor. Vivekananda became a 'Sanyasi' (monk) and took up the name 'Swami Vivekananda'.
            With the financial help from Maharaja of Khetri he attended the World Parliament of Religions in 1893 in
            Chicago to make the West realise the greatness of Hindu religion. He began his address with the words "My dear
            Sisters and Brothers of America". This delighted the audience, as this greeting reflected the spirit of universal
            brotherhood. He took several religious tours to America and Europe. It was during this period that Margaret, a
            young lady, became his disciple and later came to be known as Sister Nivedita. Swami Vivekananda died while
            meditating at the Ramakrishna Math in Belur, on 4 July 1902. He left behind an immortal legacy for the youth
            of India """,
        "questions": [
            {
                "question": "What does the word 'orator' mean?",
                "options": [
                    "a person who discovers a path",
                    "a public speaker, especially one who is skilled.",
                    "a protest leader",
                    "an explorer"
                ],
                "answer": "a public speaker, especially one who is skilled."
            },
            {
                "question": "Vivekananda founded the - ",
                "options": ["Vedanta", "Ramakrishna Mission", "Some devotional songs", "Presidency college", "Not mentioned in the passage"],
                "answer": "Chicago"
            }
        ]
    },
    {
        "type": "mcq",
        "section": "Reasoning",
        "question": "Find next number: 2, 6, 12, 20, ?",
        "options": ["28", "30", "26", "24"],
        "answer": "30"
    }
]

# -----------------------------
# FLATTEN QUESTIONS
# -----------------------------
def flatten_questions(qs):
    flat = []
    for block in qs:
        if block.get("type") == "passage":
            for q in block["questions"]:
                flat.append({
                    "section": block["section"],
                    "passage": block["passage"],
                    "question": q["question"],
                    "options": q["options"],
                    "answer": q["answer"]
                })
        else:
            flat.append({
                "section": block["section"],
                "passage": "",
                "question": block["question"],
                "options": block["options"],
                "answer": block["answer"]
            })
    return flat

questions = flatten_questions(questions)

# -----------------------------
# SESSION STATE INIT
# -----------------------------
if "current_q" not in st.session_state:
    st.session_state.current_q = 0

if "answers" not in st.session_state:
    st.session_state.answers = {}

if "start_time" not in st.session_state:
    st.session_state.start_time = time.time()

if "submitted" not in st.session_state:
    st.session_state.submitted = False

# -----------------------------
# TIMER
# -----------------------------
elapsed = time.time() - st.session_state.start_time
remaining = int(TOTAL_TIME - elapsed)

if remaining <= 0:
    st.session_state.submitted = True
    remaining = 0

mins, secs = divmod(remaining, 60)
st.sidebar.title("⏳ Timer")
st.sidebar.write(f"{mins:02}:{secs:02}")

# -----------------------------
# SCORE FUNCTION
# -----------------------------
def calculate_score():
    score = 0
    for i, q in enumerate(questions):
        if i in st.session_state.answers:
            if st.session_state.answers[i] == q["answer"]:
                score += 1
            else:
                score -= 0.25
    return score

# -----------------------------
# SUBMIT VIEW
# -----------------------------
if st.session_state.submitted:
    st.title("✅ Test Submitted")

    score = calculate_score()
    st.write(f"### 📊 Score: {score:.2f} / {len(questions)}")

    st.stop()

# -----------------------------
# LOAD CURRENT QUESTION
# -----------------------------
q_index = st.session_state.current_q
q = questions[q_index]

st.title(f"Question {q_index + 1} / {len(questions)}")
st.write(f"**Section:** {q['section']}")

# -----------------------------
# PASSAGE
# -----------------------------
if q["passage"]:
    st.markdown(
        f"""
        <div style="border:1px solid gray; padding:10px;
        height:200px; overflow:auto;">
        {q["passage"]}
        </div>
        """,
        unsafe_allow_html=True
    )

# -----------------------------
# QUESTION
# -----------------------------
st.write(f"### {q['question']}")

# -----------------------------
# OPTIONS
# -----------------------------
selected = st.radio(
    "Choose an answer:",
    q["options"],
    index=q["options"].index(st.session_state.answers.get(q_index)) 
    if q_index in st.session_state.answers else None
)

# Save answer
if selected:
    st.session_state.answers[q_index] = selected

# -----------------------------
# NAVIGATION
# -----------------------------
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("⬅ Previous"):
        if q_index > 0:
            st.session_state.current_q -= 1

with col2:
    if st.button("Next ➡"):
        if q_index < len(questions) - 1:
            st.session_state.current_q += 1

with col3:
    if st.button("Submit Test"):
        st.session_state.submitted = True
