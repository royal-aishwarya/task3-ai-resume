"""
chains/pipeline.py
------------------
LangChain LCEL pipeline for AI Resume Screening.
Uses modular chains:
  1. skill_extraction_chain
  2. matching_chain
  3. scoring_chain
  4. explanation_chain
All chained together via .invoke() with LangSmith tracing enabled.
"""

from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from langsmith import traceable

from prompts.templates import (
    SKILL_EXTRACTION_TEMPLATE,
    MATCHING_TEMPLATE,
    SCORING_TEMPLATE,
    EXPLANATION_TEMPLATE,
)


# ─────────────────────────────────────────────────────────────
# LLM SETUP (Groq - llama3-8b-8192 is fast & free)
# ─────────────────────────────────────────────────────────────
def get_llm(temperature: float = 0.2) -> ChatGroq:
    """
    Initialize Groq LLM.
    Uses llama-3.1-8b-instant - fast, free, and accurate.
    Low temperature (0.2) for consistent, factual outputs.
    """
    return ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=temperature,
    )


# ─────────────────────────────────────────────────────────────
# INDIVIDUAL CHAINS (LCEL)
# ─────────────────────────────────────────────────────────────

def build_extraction_chain(llm: ChatGroq):
    """Chain 1: Extract skills, experience, tools from resume."""
    return SKILL_EXTRACTION_TEMPLATE | llm | StrOutputParser()


def build_matching_chain(llm: ChatGroq):
    """Chain 2: Match extracted profile against job description."""
    return MATCHING_TEMPLATE | llm | StrOutputParser()


def build_scoring_chain(llm: ChatGroq):
    """Chain 3: Score candidate 0-100 based on match analysis."""
    return SCORING_TEMPLATE | llm | StrOutputParser()


def build_explanation_chain(llm: ChatGroq):
    """Chain 4: Generate explainable recommendation for recruiter."""
    return EXPLANATION_TEMPLATE | llm | StrOutputParser()


# ─────────────────────────────────────────────────────────────
# FULL PIPELINE (with LangSmith @traceable decorator)
# ─────────────────────────────────────────────────────────────

@traceable(
    name="resume_screening_pipeline",
    tags=["resume-screening", "groq", "langchain"],
    metadata={"version": "1.0", "project": "AI Resume Screener"},
)
def run_resume_screening(
    resume: str,
    job_description: str,
    candidate_name: str,
    candidate_type: str,
) -> dict:
    """
    Full 4-step AI Resume Screening Pipeline.
    
    Args:
        resume:          Raw resume text
        job_description: Job description text
        candidate_name:  Name of the candidate
        candidate_type:  "Strong", "Average", or "Weak"
    
    Returns:
        dict with all pipeline outputs + final recommendation
    """
    llm = get_llm()

    print(f"\n{'='*60}")
    print(f"  Processing: {candidate_name} ({candidate_type})")
    print(f"{'='*60}")

    # ── Step 1: Skill Extraction ──────────────────────────────
    print("\n[Step 1] Extracting skills and experience...")
    extraction_chain = build_extraction_chain(llm)
    extracted_profile = extraction_chain.invoke({"resume": resume})
    print("  ✓ Extraction complete")

    # ── Step 2: Matching ──────────────────────────────────────
    print("[Step 2] Matching against job description...")
    matching_chain = build_matching_chain(llm)
    match_analysis = matching_chain.invoke({
        "extracted_profile": extracted_profile,
        "job_description": job_description,
    })
    print("  ✓ Matching complete")

    # ── Step 3: Scoring ───────────────────────────────────────
    print("[Step 3] Calculating fit score...")
    scoring_chain = build_scoring_chain(llm)
    score_result = scoring_chain.invoke({
        "match_analysis": match_analysis,
        "job_description": job_description,
    })
    print("  ✓ Scoring complete")

    # ── Step 4: Explanation ───────────────────────────────────
    print("[Step 4] Generating explanation and recommendation...")
    explanation_chain = build_explanation_chain(llm)
    explanation = explanation_chain.invoke({
        "candidate_name": candidate_name,
        "score_result": score_result,
        "match_analysis": match_analysis,
        "job_description": job_description,
    })
    print("  ✓ Explanation complete")

    # ── Package results ───────────────────────────────────────
    result = {
        "candidate_name":   candidate_name,
        "candidate_type":   candidate_type,
        "extracted_profile": extracted_profile,
        "match_analysis":   match_analysis,
        "score_result":     score_result,
        "explanation":      explanation,
    }

    return result
