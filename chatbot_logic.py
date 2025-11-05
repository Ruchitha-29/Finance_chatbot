import os
import openai
import json

openai.api_key = os.getenv("OPENAI_API_KEY")

def get_fallback_response(query, income, expenses, age, goal):
    """Fallback responses when API key is not available"""
    query_lower = query.lower()
    
    # SIP information
    if "sip" in query_lower:
        return """**SIP (Systematic Investment Plan)** is a method of investing in mutual funds where you invest a fixed amount regularly (typically monthly) over a long period.

**Key Benefits:**
- **Rupee Cost Averaging**: You buy more units when prices are low and fewer when prices are high
- **Power of Compounding**: Your money grows exponentially over time
- **Discipline**: Helps you save regularly and build wealth
- **Flexibility**: You can start with as little as ₹500 per month
- **Long-term Wealth Creation**: Ideal for goals like retirement, children's education, etc.

**Example:** If you invest ₹5,000 monthly in a SIP with 12% annual returns:
- After 10 years: ~₹11.5 lakhs
- After 20 years: ~₹49.5 lakhs
- After 30 years: ~₹1.75 crores

**Tip:** Start your SIP early and stay invested for the long term to maximize returns!"""
    
    # Tax saving
    elif any(word in query_lower for word in ["tax", "80c", "elss", "nps"]):
        return """**Tax Saving Options:**

1. **ELSS (Equity Linked Savings Scheme)** - Mutual funds under Section 80C
   - Lock-in period: 3 years
   - Potential for higher returns
   - Tax deduction up to ₹1.5 lakhs

2. **NPS (National Pension System)** - Retirement savings
   - Additional deduction under Section 80CCD(1B): ₹50,000
   - Tax benefits on both contribution and withdrawal

3. **Other Section 80C options:**
   - PPF, EPF
   - Life Insurance Premium
   - Tax-saving Fixed Deposits
   - Principal repayment of home loan"""
    
    # Savings
    elif any(word in query_lower for word in ["save", "saving", "budget"]):
        savings = income - expenses
        savings_rate = (savings / income * 100) if income > 0 else 0
        return f"""**Savings Tips:**

Based on your profile:
- Monthly Income: ₹{income:,}
- Monthly Expenses: ₹{expenses:,}
- Current Savings: ₹{savings:,} ({savings_rate:.1f}% of income)

**Recommendations:**
- Aim to save at least 20-30% of your income
- Follow the **50/30/20 rule**: 50% needs, 30% wants, 20% savings
- Set up automatic transfers to savings account
- Consider starting a SIP with your savings
- Build an emergency fund (6 months of expenses)"""
    
    # Investment
    elif any(word in query_lower for word in ["invest", "investment", "mutual fund"]):
        return """**Investment Suggestions:**

1. **Start a SIP** in diversified equity mutual funds
2. **Diversify** across:
   - Large-cap funds (stable)
   - Mid-cap funds (growth)
   - Small-cap funds (aggressive)
3. **Consider your age and risk tolerance**
4. **Long-term focus** (minimum 5-7 years for equity)
5. **Review regularly** but don't panic sell

**Remember:** Start early, invest regularly, stay invested for the long term!"""
    
    # Default fallback
    else:
        return f"""I can help you with:
- **SIP (Systematic Investment Plan)** - Ask me "What is SIP?"
- **Tax Saving** - ELSS, NPS, Section 80C
- **Savings Tips** - Budgeting and saving strategies
- **Investment Advice** - Mutual funds, long-term planning

**Note:** To get AI-powered personalized responses, please set your OPENAI_API_KEY in a .env file.
Your current financial profile:
- Income: ₹{income:,}/month
- Expenses: ₹{expenses:,}/month
- Age: {age}
- Goal: {goal}"""

def get_chat_response(query, income, expenses, age, goal):
    prompt = f"""
    You are a friendly financial advisor chatbot for Indian users.
    User details:
    - Monthly income: ₹{income}
    - Monthly expenses: ₹{expenses}
    - Age: {age}
    - Goal: {goal}

    Answer the following query in simple, concise language and include suggestions for savings, tax planning, or investment ideas where relevant.
    Query: {query}
    """

    # Check if API key is available
    if not openai.api_key:
        return get_fallback_response(query, income, expenses, age, goal)

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "system", "content": "You are an expert financial planner."},
                      {"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response["choices"][0]["message"]["content"].strip()
    except Exception as e:
        # If API call fails, use fallback
        error_msg = str(e)
        if "API key" in error_msg or "authentication" in error_msg.lower():
            return get_fallback_response(query, income, expenses, age, goal)
        return f"⚠️ Error: {error_msg}"
