import streamlit as st
from agent import HRDocumentAgent

st.set_page_config(page_title="HR Document Agent", layout="wide")

# --- Branding ---
st.image(
    "https://www.gartner.com/pi/vendorimages/compunnel_1697620403838.png",
    width=180
)
st.title("Compunnel– HR Document Agent")
st.caption("Noida, Uttar Pradesh, India")

# --- Init Agent ---
if "agent" not in st.session_state:
    st.session_state.agent = HRDocumentAgent()

if "document" not in st.session_state:
    st.session_state.document = ""

agent = st.session_state.agent

# --- User Input ---
user_prompt = st.text_area(
    "Describe the document you want (e.g., Promotion Letter for Senior Analyst)",
    height=120
)

# --- Generate ---
if st.button("Generate Document"):
    with st.spinner("Agent is working..."):
        doc_type = agent.classify_intent(user_prompt)
        document = agent.generate_document(doc_type, user_prompt)
        st.session_state.document = document

# --- Editor ---
if st.session_state.document:
    st.subheader("✏️ Edit Document")
    edited_doc = st.text_area(
        "Editable Document",
        value=st.session_state.document,
        height=400
    )

    st.session_state.document = edited_doc  # 🔥 CRITICAL FIX

    # --- Refinement ---
    refine_instruction = st.text_input(
        "Refinement instruction (e.g., add promotion effective date)"
    )

    if st.button("Refine with Agent"):
        with st.spinner("Refining..."):
            refined = agent.refine_document(
                st.session_state.document,
                refine_instruction
            )
            st.session_state.document = refined
            st.rerun()  # ✅ Correct API

    # --- Download ---
    st.download_button(
        "📥 Download Document",
        data=st.session_state.document,
        file_name="HR_Document.txt",
        mime="text/plain"
    )
