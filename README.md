# Smart Loan Eligibility Advisor (LangChain Capstone)

## Overview
An AI-powered Smart Loan Eligibility Advisor built with **LangChain**, **Hugging Face Hub**, and **Streamlit**.
This app lets users:
- Ask FAQs about loans and banking products.
- Check personalized loan eligibility (based on income, age, credit score, employment).
- Upload and summarize loan documents / T&Cs.

## Run locally
1. Unzip the project and `cd` into the folder.
2. Create a `.env` file containing your Hugging Face token:
   ```env
   HUGGINGFACEHUB_API_TOKEN=hf_...
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

## Files
- `app.py` — Streamlit front-end
- `config.py` — loads environment variables
- `utils/faq_chain.py` — small FAQ retrieval chain using FAISS
- `utils/loan_chain.py` — loan eligibility LLM chain
- `utils/doc_chain.py` — document summarization helper
- `Dockerfile` — containerize the app
- `.github/workflows/deploy.yml` — example CI workflow (build & push docker)
