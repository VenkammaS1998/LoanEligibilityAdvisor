from langchain.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain_community.llms import HuggingFacePipeline
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline


def _build_vectorstore_from_faqs():
    faqs = [
        {"q":"What is the interest rate for a personal loan?", "a":"Interest rates vary; typical personal loan rates range from 10% to 18% per annum."},
        {"q":"What documents are required for a home loan?", "a":"Usually: identity proof, address proof, income proof, property documents, and KYC."},
        {"q":"How long does loan approval take?", "a":"Approval depends on the product and KYC, typically 1-7 business days."},
        {"q":"Can I prepay my loan?", "a":"Most banks allow prepayment; prepayment charges may apply depending on the product."},
    ]
    texts = [f"Q: {f['q']} A: {f['a']}" for f in faqs]
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = FAISS.from_texts(texts, embeddings)
    return vectorstore


def _build_local_llm(max_new_tokens: int = 256):
    model_id = "google/flan-t5-small"
    tokenizer = AutoTokenizer.from_pretrained(model_id)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_id)
    gen_pipeline = pipeline(
        "text2text-generation",
        model=model,
        tokenizer=tokenizer,
        max_new_tokens=max_new_tokens,
    )
    return HuggingFacePipeline(pipeline=gen_pipeline)


def create_faq_chain():
    vectorstore = _build_vectorstore_from_faqs()
    llm = _build_local_llm(max_new_tokens=256)
    return RetrievalQA.from_chain_type(llm=llm, retriever=vectorstore.as_retriever())
