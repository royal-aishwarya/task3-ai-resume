"""
main.py
-------
AI Resume Screening System - Main Entry Point
=============================================
Pipeline: Resume → Extract → Match → Score → Explain → Trace

Uses:
  - Groq (LLM backend - free & fast)
  - LangChain LCEL (pipeline)
  - LangSmith (tracing & debugging)

Author: Your Name
Date:   2025
"""

import os
from dotenv import load_dotenv

# ── Load environment variables (.env file) ────────────────────
load_dotenv()

# ── Validate required env vars before imports ─────────────────
def validate_env():
    """Check that all required API keys are set."""
    required = {
        "GROQ_API_KEY":         "https://console.groq.com/keys",
        "LANGCHAIN_API_KEY":    "https://smith.langchain.com/",
    }
    missing = []
    for key, url in required.items():
        if not os.getenv(key) or os.getenv(key, "").startswith("your_"):
            missing.append(f"  - {key}  →  Get it at: {url}")
    
    if missing:
        print("\n❌ Missing or placeholder API keys in your .env file:")
        for m in missing:
            print(m)
        print("\n📝 Steps to fix:")
        print("  1. Copy .env.example → .env")
        print("  2. Fill in your actual API keys")
        print("  3. Run again: python main.py\n")
        exit(1)

validate_env()

# ── Now safe to import (env vars are loaded) ──────────────────
from chains.pipeline import run_resume_screening
from samples.data import JOB_DESCRIPTION, CANDIDATES
from utils.reporter import print_full_report, print_summary_table, save_report


# ─────────────────────────────────────────────────────────────
# MAIN RUNNER
# ─────────────────────────────────────────────────────────────
def main():
    print("\n" + "🚀 " * 20)
    print("  AI RESUME SCREENING SYSTEM")
    print("  Powered by: Groq + LangChain + LangSmith")
    print("🚀 " * 20)

    print(f"\n📋 Job Description loaded: Senior Data Scientist role")
    print(f"👥 Candidates to screen: {len(CANDIDATES)}")
    print(f"📡 LangSmith Tracing: {os.getenv('LANGCHAIN_TRACING_V2', 'false').upper()}")
    print(f"🔬 LangSmith Project: {os.getenv('LANGCHAIN_PROJECT', 'default')}")

    results = []

    # ── Screen each candidate ─────────────────────────────────
    for candidate in CANDIDATES:
        result = run_resume_screening(
            resume          = candidate["resume"],
            job_description = JOB_DESCRIPTION,
            candidate_name  = candidate["name"],
            candidate_type  = candidate["type"],
        )
        results.append(result)

        # Print full report for this candidate
        print_full_report(result)

    # ── Print summary table ───────────────────────────────────
    print_summary_table(results)

    # ── Save report to file ───────────────────────────────────
    save_report(results, "screening_report.txt")

    print("\n✅ All done! Open LangSmith to view your traces:")
    print("   https://smith.langchain.com/\n")


# ─────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    main()
