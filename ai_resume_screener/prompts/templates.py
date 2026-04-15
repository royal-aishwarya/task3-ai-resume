"""
prompts/templates.py
--------------------
All LangChain PromptTemplates used in the Resume Screening pipeline.
Follows prompt engineering best practices:
  - Clear instructions
  - Strict output constraints
  - Anti-hallucination rules
"""

from langchain_core.prompts import PromptTemplate


# ─────────────────────────────────────────────────────────────
# STEP 1: SKILL EXTRACTION PROMPT
# ─────────────────────────────────────────────────────────────
SKILL_EXTRACTION_TEMPLATE = PromptTemplate(
    input_variables=["resume"],
    template="""You are an expert HR analyst specializing in technical resume parsing.

Your task is to extract structured information from the resume below.

STRICT RULES (follow exactly):
- ONLY extract information explicitly mentioned in the resume.
- Do NOT assume, infer, or add skills that are not written.
- Do NOT hallucinate tools or technologies.
- If a field has no data, write "Not mentioned".

Resume:
\"\"\"
{resume}
\"\"\"

Extract the following in this exact format:

SKILLS:
- [List each technical skill explicitly mentioned]

EXPERIENCE:
- Total years: [X years]
- [List each role: Title | Company | Duration]

TOOLS & TECHNOLOGIES:
- [List each tool/technology/framework explicitly mentioned]

EDUCATION:
- [Degree | Institution | Year]

KEY ACHIEVEMENTS:
- [List any quantified achievements, e.g., "Improved CTR by 23%"]

Remember: Only extract what is EXPLICITLY stated in the resume above.
"""
)


# ─────────────────────────────────────────────────────────────
# STEP 2: MATCHING PROMPT
# ─────────────────────────────────────────────────────────────
MATCHING_TEMPLATE = PromptTemplate(
    input_variables=["extracted_profile", "job_description"],
    template="""You are a senior technical recruiter performing a detailed gap analysis.

Compare the candidate's extracted profile against the job description and identify matches and gaps.

STRICT RULES:
- Only reference skills that appear in the extracted profile.
- Do NOT assume the candidate has a skill unless it is listed.
- Be objective and factual.

Extracted Candidate Profile:
\"\"\"
{extracted_profile}
\"\"\"

Job Description:
\"\"\"
{job_description}
\"\"\"

Provide your analysis in this exact format:

MATCHED SKILLS:
- [List skills the candidate HAS that match job requirements]

MISSING SKILLS:
- [List required skills NOT found in the candidate's profile]

EXPERIENCE MATCH:
- Required: [X years from JD] | Candidate has: [Y years from profile]
- Match status: [Exceeds / Meets / Below requirement]

TOOLS MATCH:
- Required tools found: [List matching tools]
- Required tools missing: [List missing tools]

OVERALL MATCH STRENGTH: [Strong / Moderate / Weak]
"""
)


# ─────────────────────────────────────────────────────────────
# STEP 3: SCORING PROMPT  (with few-shot examples)
# ─────────────────────────────────────────────────────────────
SCORING_TEMPLATE = PromptTemplate(
    input_variables=["match_analysis", "job_description"],
    template="""You are an AI scoring engine for resume evaluation.

Score the candidate on a scale of 0 to 100 based on the match analysis below.

SCORING RULES:
- Skills match:      40 points max
- Experience match:  25 points max
- Tools match:       20 points max
- Achievements:      15 points max
- Penalize heavily for missing REQUIRED skills
- Do NOT give bonus points for skills not in the job description

FEW-SHOT EXAMPLES (for calibration):

Example 1:
  - Has 9/10 required skills, 6 years experience, all tools present → Score: 92
  
Example 2:
  - Has 5/10 required skills, 3 years experience, some tools missing → Score: 55
  
Example 3:
  - Has 2/10 required skills, 0 years relevant experience, most tools missing → Score: 18

Match Analysis:
\"\"\"
{match_analysis}
\"\"\"

Job Description (for reference):
\"\"\"
{job_description}
\"\"\"

Provide your scoring in this exact format:

SCORE BREAKDOWN:
- Skills Match Score:      [0-40] / 40
- Experience Score:        [0-25] / 25
- Tools Score:             [0-20] / 20
- Achievements Score:      [0-15] / 15

FINAL SCORE: [0-100] / 100

SCORE CATEGORY: [Excellent (80-100) / Good (60-79) / Average (40-59) / Poor (0-39)]
"""
)


# ─────────────────────────────────────────────────────────────
# STEP 4: EXPLANATION / RECOMMENDATION PROMPT
# ─────────────────────────────────────────────────────────────
EXPLANATION_TEMPLATE = PromptTemplate(
    input_variables=["candidate_name", "score_result", "match_analysis", "job_description"],
    template="""You are an expert AI recruiter providing a clear hiring recommendation.

Write a professional, honest, and explainable assessment for the hiring team.

RULES:
- Be specific. Reference actual skills/gaps from the analysis.
- Do NOT fabricate missing skills or experiences.
- Provide actionable recommendation.

Candidate: {candidate_name}

Score Result:
\"\"\"
{score_result}
\"\"\"

Match Analysis:
\"\"\"
{match_analysis}
\"\"\"

Job Description:
\"\"\"
{job_description}
\"\"\"

Provide your final report in this format:

CANDIDATE SUMMARY:
[2-3 sentence summary of the candidate's profile]

WHY THIS SCORE:
[Explain specifically why they received this score - mention matched skills, gaps, and experience level]

KEY STRENGTHS:
- [List 2-4 genuine strengths relevant to this role]

KEY GAPS:
- [List specific missing skills or experience gaps]

HIRING RECOMMENDATION:
[Strong Hire / Hire / Maybe / Do Not Hire]

NEXT STEPS:
[Suggest: interview, skill test, reject, or put on hold with reason]
"""
)
