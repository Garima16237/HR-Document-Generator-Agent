from groq import Groq
import streamlit as st


class HRDocumentAgent:
    """
    Agentic HR Document Generator

    Purpose:
    - Acts as the Document Agent in the HR Agent ecosystem
    - Generates compliant HR documents such as Offer, Promotion, Warning, etc.

    Capabilities:
    - Intent classification (Planner Agent)
    - Document-type reasoning
    - Controlled, policy-driven generation
    - Human-in-the-loop refinement
    """

    # 🔹 Agent Metadata (ADDED – does not affect existing logic)
    AGENT_NAME = "Document Agent"
    AGENT_DESCRIPTION = (
        "Manages, generates, and refines official HR documents "
        "with policy compliance and professional formatting."
    )

    def __init__(self):
        # ✅ Groq client (NO base_url)
        self.client = Groq(
            api_key=st.secrets["GROQ_API_KEY"]
        )

        self.model = "llama-3.3-70b-versatile"

        # 📄 Document-specific rules (this makes it agentic)
        self.DOCUMENT_RULES = {
            "Promotion Letter": """
            - Mention previous role and promoted role
            - Mention effective date of promotion
            - Positive and motivational tone
            - Appreciation of performance
            """,

            "Warning Letter": """
            - Clearly mention issue or misconduct
            - Reference policy or expected behavior
            - Professional, firm, non-threatening tone
            - Mention corrective action and timeline
            """,

            "Termination Letter": """
            - Mention reason professionally
            - Specify last working day
            - Mention final settlement and handover
            - Neutral, compliant tone
            """,

            "Offer Letter": """
            - Mention designation, CTC, joining date
            - Mention employment type
            - Formal onboarding tone
            """,

            "Experience Letter": """
            - Mention duration of employment
            - Mention last role
            - Positive closure tone
            """,

            "Appointment Letter": """
            - Mention role, department, joining date
            - Employment terms summary
            - Formal corporate tone
            """
        }

    # ------------------------------------------------------------------
    # 🧠 STEP 1: Intent Classification (Planner Agent)
    # ------------------------------------------------------------------
    def classify_intent(self, user_prompt: str) -> str:
        prompt = f"""
        Identify the HR document type requested.

        Choose ONE option only:
        - Promotion Letter
        - Warning Letter
        - Termination Letter
        - Offer Letter
        - Experience Letter
        - Appointment Letter

        User Request:
        {user_prompt}

        Respond with only the document name.
        """

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content.strip()

    # ------------------------------------------------------------------
    # ✍️ STEP 2: Document Generation (Writer Agent)
    # ------------------------------------------------------------------
    def generate_document(self, doc_type: str, user_prompt: str) -> str:
        rules = self.DOCUMENT_RULES.get(doc_type, "")

        system_prompt = f"""
        You are a senior HR documentation agent.

        Generate a PROFESSIONAL {doc_type}.

        Company: Compunnel Digital
        Location: Noida, Uttar Pradesh, India

        STRICT RULES:
        - Do NOT include company logo or images
        - Do NOT include placeholders like [LOGO]
        - Start with Date and Subject
        - Use formal HR letter formatting
        - Avoid generic employment templates
        - Follow the document-specific rules below

        DOCUMENT RULES:
        {rules}
        """

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )

        return response.choices[0].message.content.strip()

    # ------------------------------------------------------------------
    # 🔁 STEP 3: Refinement (Editor Agent – Human-in-the-loop)
    # ------------------------------------------------------------------
    def refine_document(self, current_document: str, instruction: str) -> str:
        prompt = f"""
        You are an HR document editor.

        DOCUMENT:
        {current_document}

        EDIT INSTRUCTION:
        {instruction}

        Update the document professionally.
        Preserve formal tone and structure.
        """

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content.strip()
