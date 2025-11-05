import streamlit as st
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
import openai
import os
from dotenv import load_dotenv

load_dotenv()

# -----------------------------
# CONFIGURATION
# -----------------------------
MODEL_ID = "ibm-granite/granite-3.3-2b-instruct"
hf_token = os.getenv("HUGGINGFACE_TOKEN")
openai.api_key = os.getenv("OPENAI_API_KEY")

# -----------------------------
# GRANITE LOADING
# -----------------------------
@st.cache_resource
def load_granite_model():
    try:
        tokenizer = AutoTokenizer.from_pretrained(MODEL_ID, token=hf_token)
        model = AutoModelForCausalLM.from_pretrained(
            MODEL_ID, token=hf_token, torch_dtype=torch.float32
        )
        return tokenizer, model
    except Exception as e:
        print(f"⚠️ Granite model failed to load: {e}")
        return None, None

tokenizer, model = load_granite_model()
use_granite = model is not None

# -----------------------------
# FINANCE-FOCUSED PROMPT
# -----------------------------
FINOVA_SYSTEM_PROMPT = """You are Finova, a friendly and knowledgeable financial assistant.
Your role is to help users understand personal finance topics — like budgeting, savings, 
investments, credit cards, mutual funds, loans, and the stock market.

Rules:
1. Only answer questions related to finance, money, or economics.
2. If the user asks about anything unrelated to finance, respond with:
   "I'm sorry, I can only assist with finance-related questions. Could you ask something about money, savings, or investments?"
3. Keep answers short, clear, and easy to understand.
4. Include examples or numbers when possible.
"""

# -----------------------------
# RESPONSE GENERATION
# -----------------------------
def generate_response(prompt):
    finance_prompt = f"{FINOVA_SYSTEM_PROMPT}\n\nUser: {prompt}\nFinova:"
    
    if use_granite:
        try:
            inputs = tokenizer(finance_prompt, return_tensors="pt")
            outputs = model.generate(
                **inputs,
                max_new_tokens=250,
                temperature=0.7,
                top_p=0.9,
                do_sample=True
            )
            result = tokenizer.decode(outputs[0], skip_special_tokens=True)
            return result.split("Finova:")[-1].strip()
        except Exception as e:
            print(f"⚠️ Granite generation failed: {e}")
            pass

    # Fallback to OpenAI
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": FINOVA_SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ]
        )
        return response.choices[0].message["content"]
    except Exception as e:
        return f"⚠️ Both Granite and OpenAI failed: {e}"

# -----------------------------
# STREAMLIT UI
# -----------------------------
st.set_page_config(page_title="Finova - Finance Chatbot", layout="wide")
st.title("💰 Finova: Your Personal Finance Chatbot")

st.sidebar.header("💡 Smart Finance Tips")
st.sidebar.info("""
- Track your monthly expenses.
- Follow the 50/30/20 rule (Needs/Wants/Savings).
- Build an emergency fund worth 6 months' expenses.
- Diversify investments to manage risk.
- Review your credit score every 3 months.
""")

# Chat Interface
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask about budgeting, investing, or saving 💬"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Analyzing your financial question..."):
            response = generate_response(prompt)
            st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})

st.markdown("---")
st.caption("💎 Powered by IBM Granite 3.3-2B (Finance-only) with OpenAI fallback")
