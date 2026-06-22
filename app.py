import streamlit as st

# --- Page Config ---
st.set_page_config(
    page_title="Flashcard Quiz | CodeAlpha",
    page_icon="📚",
    layout="centered"
)

# --- Custom CSS for Professional Look ---
st.markdown("""
<style>
    .main-card {
        padding: 2rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        text-align: center;
        margin: 1.5rem 0;
        color: white;
    }
    .question-text {
        font-size: 1.8rem;
        font-weight: 600;
        margin: 1rem 0;
    }
    .stButton>button {
        border-radius: 10px;
        height: 3rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# --- Initialize Session State ---
def init_session():
    if 'flashcards' not in st.session_state:
        st.session_state.flashcards = [
            {"id": 1, "question": "Python ka founder kon hai?", "answer": "Guido van Rossum", "category": "Programming"},
            {"question": "HTML ka full form?", "answer": "HyperText Markup Language", "category": "Web Dev"},
            {"question": "Machine Learning ki 3 main types?", "answer": "Supervised, Unsupervised, Reinforcement", "category": "AI"},
            {"question": "SQL ka full form?", "answer": "Structured Query Language", "category": "Database"},
        ]
    if 'current_index' not in st.session_state:
        st.session_state.current_index = 0
    if 'show_answer' not in st.session_state:
        st.session_state.show_answer = False
    if 'score' not in st.session_state:
        st.session_state.score = 0

init_session()

# --- Header ---
st.title("📚 Flashcard Quiz App")
st.caption("**CodeAlpha AI Internship - Task 1 | App Development Domain**")
st.markdown("---")

# --- Main Flashcard Display ---
if st.session_state.flashcards:
    total_cards = len(st.session_state.flashcards)
    current_card = st.session_state.flashcards[st.session_state.current_index]
    
    # Progress Bar
    st.progress((st.session_state.current_index + 1) / total_cards)
    st.caption(f"Card {st.session_state.current_index + 1} of {total_cards} | Category: {current_card['category']}")
    
    # Main Card UI
    st.markdown(f"""
    <div class="main-card">
        <p style="opacity:0.8; font-size:0.9rem;">QUESTION</p>
        <div class="question-text">{current_card['question']}</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Show Answer Section
    if st.session_state.show_answer:
        st.success(f"**✅ Answer:** {current_card['answer']}")
    
    # --- Control Buttons ---
    col1, col2, col3, col4 = st.columns([1, 1, 1, 1])
    
    with col1:
        if st.button("⬅️ Previous", use_container_width=True, disabled=st.session_state.current_index == 0):
            st.session_state.current_index -= 1
            st.session_state.show_answer = False
            st.rerun()
    
    with col2:
        if st.button("🙈 Show/Hide", use_container_width=True):
            st.session_state.show_answer = not st.session_state.show_answer
            st.rerun()
    
    with col3:
        if st.button("➡️ Next", use_container_width=True, disabled=st.session_state.current_index == total_cards - 1):
            st.session_state.current_index += 1
            st.session_state.show_answer = False
            st.rerun()
            
    with col4:
        if st.button("🗑️ Delete", use_container_width=True, type="secondary"):
            st.session_state.flashcards.pop(st.session_state.current_index)
            if st.session_state.current_index >= len(st.session_state.flashcards) and len(st.session_state.flashcards) > 0:
                st.session_state.current_index = len(st.session_state.flashcards) - 1
            st.session_state.show_answer = False
            st.rerun()

else:
    st.warning("No flashcards available. Add some below!")

# --- Add New Flashcard Section ---
st.markdown("---")
with st.expander("➕ **Add New Flashcard**", expanded=False):
    with st.form("add_card_form", clear_on_submit=True):
        col_a, col_b = st.columns(2)
        with col_a:
            new_question = st.text_input("Question*", placeholder="Enter your question")
            new_category = st.selectbox("Category", ["Programming", "Web Dev", "AI", "Database", "General"])
        with col_b:
            new_answer = st.text_area("Answer*", placeholder="Enter the answer", height=100)
        
        submitted = st.form_submit_button("Add Flashcard", use_container_width=True)
        if submitted:
            if new_question and new_answer:
                st.session_state.flashcards.append({
                    "id": len(st.session_state.flashcards) + 1,
                    "question": new_question,
                    "answer": new_answer,
                    "category": new_category
                })
                st.success("Flashcard added successfully!")
                st.rerun()
            else:
                st.error("Question and Answer are required!")

# --- Footer ---
st.markdown("---")
st.caption("Submitted to **@CodeAlpha** | Built with Python & Streamlit | #CodeAlpha #AI #AppDevelopment")