# 💰 Finova – AI-Powered Personal Finance Chatbot

An intelligent, AI-powered personal finance chatbot designed to help users understand money management, budgeting, savings, investments and tax planning through simple, interactive conversations.

Finova combines Large Language Models (LLMs) with a user-friendly Streamlit interface to provide accessible financial information and guidance.

---

## 📌 Overview

Managing personal finances can be challenging, especially when users lack access to reliable financial guidance. Understanding investments, savings strategies, mutual funds and tax-saving options often requires financial knowledge.

**Finova** aims to simplify personal finance by providing an interactive AI-powered assistant that answers finance-related questions in clear and understandable language.

The chatbot is designed to focus exclusively on finance-related queries and provides relevant information about budgeting, savings, investments, loans, credit cards and financial planning.

---

## ✨ Features

- **AI-Powered Conversations:** Uses IBM Granite 3.3-2B Instruct to generate natural-language responses to financial queries.
- **Personal Finance Guidance:** Provides information about budgeting, savings, investments, mutual funds, SIPs and tax-saving options.
- **Finance-Focused Responses:** Uses a dedicated system prompt to keep conversations relevant to financial topics.
- **Fallback Response Mechanism:** Includes an OpenAI API fallback when the primary Granite model fails.
- **Smart Finance Tips:** Displays practical financial tips, including the 50/30/20 budgeting rule and emergency fund recommendations.
- **Interactive Chat Interface:** Provides a conversational experience using Streamlit.
- **Savings Growth Visualization:** Includes a Plotly-based module to visualize illustrative savings growth over a 10-year period.
- **Indian Financial Context:** Includes information about Indian tax-saving options such as ELSS, NPS and Section 80C.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive chatbot interface |
| IBM Granite 3.3-2B | Primary Large Language Model |
| Hugging Face Transformers | Model integration and text generation |
| PyTorch | Deep learning framework |
| OpenAI API | Alternative response generation |
| Plotly | Financial growth visualization |
| JSON | Storage of predefined financial tips |
| Python Dotenv | Environment variable management |

---

## 🏗️ Project Architecture

Finova follows a simple AI-powered response generation workflow.

1. **User Input:** The user enters a finance-related question through the Streamlit chat interface.
2. **Prompt Engineering:** The input is combined with a predefined system prompt that establishes the chatbot's financial domain and response guidelines.
3. **AI Processing:** The IBM Granite 3.3-2B Instruct model processes the prompt and generates a response.
4. **Fallback Handling:** If the primary model cannot be loaded or fails during response generation, the application attempts to use the OpenAI API.
5. **Response Display:** The generated response is displayed in the interactive chat interface.

### Workflow

```text
        User
          |
          v
   Streamlit Chat UI
          |
          v
    User Query Input
          |
          v
   Finance System Prompt
          |
          v
    IBM Granite 3.3-2B
          |
     +----+----+
     |         |
   Success   Failure
     |         |
     |      OpenAI API
     |       Fallback
     |         |
     +----+----+
          |
          v
    Generated Response
          |
          v
   Display in Chat UI
```

---

## 📂 Project Structure

```text
Finance_chatbot/
│
├── app.py
│   └── Main Streamlit application,
│       model integration and chat interface
│
├── chatbot_logic.py
│   └── Financial response generation,
│       personalized prompts and fallback logic
│
├── charts.py
│   └── Plotly-based savings growth visualization
│
├── finance_tips.json
│   └── Predefined financial tips for
│       savings, investments and taxation
│
├── requirements.txt
│   └── Python dependency list
│
├── .gitignore
│   └── Files excluded from version control
│
└── README.md
    └── Project documentation
```

---

## ⚙️ Installation and Setup

Follow these steps to run Finova locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Ruchitha-29/Finance_chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd Finance_chatbot
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

Install the required Python libraries:

```bash
pip install streamlit transformers torch openai python-dotenv plotly
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your API credentials:

```env
HUGGINGFACE_TOKEN=your_huggingface_token
OPENAI_API_KEY=your_openai_api_key
```

- Hugging Face token is used for accessing the Granite model.
- OpenAI API key is used as an alternative response-generation mechanism.

**Note:** Keep your API credentials private. Never commit your `.env` file or expose API keys in your source code.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser through the local Streamlit server.

---

## 🧠 Key Concepts Implemented

### 1. Large Language Model Integration

Integrated IBM Granite 3.3-2B Instruct using Hugging Face Transformers to generate context-aware responses to financial questions.

### 2. Prompt Engineering

Designed a finance-focused system prompt that guides the model to provide concise, understandable and domain-specific answers while restricting unrelated queries.

### 3. Fallback Mechanism

Implemented an alternative response-generation mechanism using the OpenAI API to improve application reliability when the primary model encounters loading or generation failures.

### 4. Financial Visualization

Implemented a Plotly-based visualization module to demonstrate projected savings growth over a 10-year period using an illustrative annual growth assumption.

### 5. Interactive Application Development

Used Streamlit to build a conversational interface with chat history, message rendering and a sidebar containing financial tips.

---

## 🚀 Future Enhancements

- Add user registration and authentication.
- Introduce expense tracking and monthly budget management.
- Integrate interactive financial dashboards.
- Add SIP and EMI calculators.
- Provide personalized investment insights based on risk tolerance and financial goals.
- Integrate real-time financial market data.
- Improve financial response accuracy through domain-specific datasets and retrieval-based techniques.
- Deploy the application on a cloud platform for wider accessibility.

---

## 🎯 Learning Outcomes

Building Finova provided practical experience in:

- Integrating Large Language Models into real-world applications.
- Understanding Hugging Face Transformers and model inference.
- Designing effective prompts for domain-specific AI responses.
- Working with API integrations and environment variables.
- Implementing fallback mechanisms for handling model failures.
- Developing interactive applications using Streamlit.
- Visualizing financial data using Plotly.
- Structuring Python applications into modular components.

---

## ⚠️ Disclaimer

Finova is an educational project designed to provide general financial information and awareness. Its responses are AI-generated and should not be considered professional financial, investment or tax advice. Users should independently verify important financial decisions.

---

## 👩‍💻 Author

**G Ruchitha**

GitHub: [@Ruchitha-29](https://github.com/Ruchitha-29)

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback!
