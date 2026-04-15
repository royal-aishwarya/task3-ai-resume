"""
utils/reporter.py
-----------------
Utility functions for formatting and displaying screening results.
"""

import re
from datetime import datetime


def extract_final_score(score_result: str) -> str:
    """Extract just the final score number from the score result text."""
    # Look for "FINAL SCORE: XX / 100"
    match = re.search(r"FINAL SCORE[:\s]+(\d+)", score_result, re.IGNORECASE)
    if match:
        return match.group(1)
    return "N/A"


def extract_recommendation(explanation: str) -> str:
    """Extract the hiring recommendation from explanation text."""
    match = re.search(
        r"HIRING RECOMMENDATION[:\s]+(Strong Hire|Hire|Maybe|Do Not Hire)",
        explanation,
        re.IGNORECASE
    )
    if match:
        return match.group(1).strip()
    return "See report"


def print_section(title: str, content: str, width: int = 60):
    """Print a nicely formatted section."""
    print(f"\n{'─'*width}")
    print(f"  {title}")
    print(f"{'─'*width}")
    print(content)


def print_full_report(result: dict):
    """Print the complete screening report for one candidate."""
    name       = result["candidate_name"]
    ctype      = result["candidate_type"]
    score      = extract_final_score(result["score_result"])
    rec        = extract_recommendation(result["explanation"])

    print(f"\n{'█'*60}")
    print(f"  CANDIDATE: {name}")
    print(f"  TYPE:      {ctype}")
    print(f"  SCORE:     {score} / 100")
    print(f"  VERDICT:   {rec}")
    print(f"{'█'*60}")

    print_section("EXTRACTED PROFILE", result["extracted_profile"])
    print_section("MATCH ANALYSIS",    result["match_analysis"])
    print_section("SCORE BREAKDOWN",   result["score_result"])
    print_section("EXPLANATION & RECOMMENDATION", result["explanation"])


def print_summary_table(results: list):
    """Print a summary comparison table of all candidates."""
    print(f"\n\n{'='*70}")
    print("  FINAL SCREENING SUMMARY")
    print(f"{'='*70}")
    print(f"  {'Candidate':<20} {'Type':<20} {'Score':>8}  {'Recommendation'}")
    print(f"  {'─'*20} {'─'*20} {'─'*8}  {'─'*20}")

    for r in results:
        score = extract_final_score(r["score_result"])
        rec   = extract_recommendation(r["explanation"])
        print(f"  {r['candidate_name']:<20} {r['candidate_type']:<20} {score:>6}/100  {rec}")

    print(f"{'='*70}")
    print(f"\n  Run completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  Check LangSmith dashboard for full traces:")
    print(f"  https://smith.langchain.com/")


def save_report(results: list, filename: str = "screening_report.txt"):
    """Save the full screening report to a text file."""
    with open(filename, "w", encoding="utf-8") as f:
        f.write("AI RESUME SCREENING SYSTEM - REPORT\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*70 + "\n\n")

        for r in results:
            f.write(f"\nCANDIDATE: {r['candidate_name']} ({r['candidate_type']})\n")
            f.write("─"*60 + "\n")
            f.write(f"EXTRACTED PROFILE:\n{r['extracted_profile']}\n\n")
            f.write(f"MATCH ANALYSIS:\n{r['match_analysis']}\n\n")
            f.write(f"SCORE RESULT:\n{r['score_result']}\n\n")
            f.write(f"EXPLANATION:\n{r['explanation']}\n")
            f.write("="*70 + "\n")

    print(f"\n  ✅ Report saved to: {filename}")
