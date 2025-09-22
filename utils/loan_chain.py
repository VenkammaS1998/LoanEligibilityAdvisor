from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_community.llms import HuggingFacePipeline
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline


def check_api_key_present():
    # Local pipeline does not require a Hugging Face token
    return True


LOAN_PROMPT = PromptTemplate(
    input_variables=["income","age","employment_status","credit_score","loan_amount","tenure_years"],
    template="""You are a helpful and responsible banking assistant.
Given a user's financial profile below, assess loan eligibility and provide:
1) A clear eligibility verdict (Eligible / Possibly Eligible / Not Eligible)
2) Short reasons (max 3 bullet points)
3) A recommended maximum loan amount (simple heuristic)
4) Any actions to improve eligibility.

User profile:
- Monthly income: {income}
- Age: {age}
- Employment status: {employment_status}
- Credit score: {credit_score}
- Requested loan amount: {loan_amount}
- Requested tenure (years): {tenure_years}

Use conservative banking heuristics. Assume monthly EMI should not exceed 50% of monthly income for safe lending.
Give numeric EMI estimate (approx) and simple math for EMI using a generic interest rate of 12% p.a.
"""
)


def _build_local_llm(max_new_tokens: int = 512):
    model_id = "google/flan-t5-small"
    tokenizer = AutoTokenizer.from_pretrained(model_id)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_id)
    gen_pipeline = pipeline(
        "text2text-generation",
        model=model,
        tokenizer=tokenizer,
        max_new_tokens=max_new_tokens,
        do_sample=False,
    )
    return HuggingFacePipeline(pipeline=gen_pipeline)


def create_loan_chain():
    llm = _build_local_llm(max_new_tokens=512)
    return LLMChain(llm=llm, prompt=LOAN_PROMPT)
