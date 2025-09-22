import streamlit as st
from utils.faq_chain import create_faq_chain
from utils.loan_chain import create_loan_chain, check_api_key_present
from utils.doc_chain import summarize_document

st.set_page_config(page_title="Smart Loan Eligibility Advisor", layout="centered")
st.title("🏦 Smart Loan Eligibility Advisor")

# Local mode runs without token


tab1, tab2, tab3 = st.tabs(["FAQs", "Loan Eligibility", "Document Summarizer"])

with tab1:
    st.header("Loan & Banking FAQs")
    query = st.text_input("Ask a banking question:")
    if query:
        chain = create_faq_chain()
        with st.spinner("Thinking..."):
            resp = chain.run(query)
        st.write(resp)

with tab2:
    st.header("Check Loan Eligibility")
    income = st.number_input("Monthly Income (INR)", min_value=0, value=25000, step=1000)
    age = st.number_input("Age", min_value=18, max_value=75, value=30)
    employment_status = st.selectbox("Employment Status", ["Salaried", "Self-employed", "Unemployed", "Student", "Retired"])
    credit_score = st.number_input("Estimated Credit Score (300-900)", min_value=300, max_value=900, value=700)
    loan_amount = st.number_input("Requested Loan Amount (INR)", min_value=10000, value=500000, step=10000)
    tenure_years = st.number_input("Requested Tenure (years)", min_value=1, max_value=30, value=5)

    if st.button("Assess Eligibility"):
        chain = create_loan_chain()
        inputs = {
            "income": income,
            "age": age,
            "employment_status": employment_status,
            "credit_score": credit_score,
            "loan_amount": loan_amount,
            "tenure_years": tenure_years
        }
        with st.spinner("Assessing eligibility..."):
            result = chain.run(inputs)
        if not result or not str(result).strip():
            # Fallback: basic heuristic
            monthly_income = float(income)
            max_emi = 0.5 * monthly_income
            # Simple EMI estimate using flat 12% p.a. approximated monthly rate
            r = 0.12 / 12.0
            n = int(tenure_years * 12)
            # Avoid div-by-zero
            if n > 0 and r > 0:
                # invert EMI formula approximately to suggest max principal
                # EMI = P * r * (1+r)^n / ((1+r)^n - 1)
                pow_ = (1 + r) ** n
                denom = (pow_ - 1)
                max_principal = max_emi * (denom) / (r * pow_)
            else:
                max_principal = monthly_income * 10
            verdict = "Eligible" if loan_amount <= max_principal else "Possibly Eligible" if loan_amount <= 1.2 * max_principal else "Not Eligible"
            result = f"Verdict: {verdict}\n\n- Max EMI (50% income): INR {max_emi:,.0f}\n- Estimated max loan: INR {max_principal:,.0f}\n- Requested: INR {loan_amount:,.0f} over {tenure_years} years\n\nTip: Improve eligibility by increasing income, reducing loan amount, or opting for longer tenure."
        st.subheader("Assessment Result")
        st.write(result)

with tab3:
    st.header("Summarize Loan Document (PDF)")
    uploaded = st.file_uploader("Upload a PDF (loan terms, statements...)", type=["pdf"])
    if uploaded is not None:
        with open(uploaded.name, "wb") as f:
            f.write(uploaded.getbuffer())
        with st.spinner("Summarizing..."):
            summary = summarize_document(uploaded.name)
        st.subheader("Document Summary")
        st.write(summary)
