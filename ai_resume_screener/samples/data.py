"""
samples/data.py
---------------
Sample resumes and job description for testing the AI Resume Screening System.
Three candidate profiles: Strong, Average, and Weak.
"""

# ─────────────────────────────────────────────────────────────
# JOB DESCRIPTION
# ─────────────────────────────────────────────────────────────
JOB_DESCRIPTION = """
Job Title: Senior Data Scientist
Company: TechCorp Analytics

About the Role:
We are looking for a Senior Data Scientist to join our AI/ML team. 
You will work on large-scale machine learning projects, build production-ready 
models, and collaborate with cross-functional teams.

Required Skills:
- Python (5+ years)
- Machine Learning (scikit-learn, XGBoost, LightGBM)
- Deep Learning (TensorFlow or PyTorch)
- SQL and data manipulation (Pandas, NumPy)
- MLOps (MLflow, Docker, Kubernetes)
- Cloud platforms (AWS, GCP, or Azure)
- Statistics and A/B Testing
- Data visualization (Matplotlib, Seaborn, Tableau)
- Strong communication and leadership skills

Nice to Have:
- NLP / LLM experience
- Spark / Big Data
- Experience with LangChain or similar frameworks

Experience Required: 4+ years in Data Science or ML Engineering
Education: B.Tech / B.E. / M.Tech in CS, Statistics, or related field
"""

# ─────────────────────────────────────────────────────────────
# RESUME 1: STRONG CANDIDATE
# ─────────────────────────────────────────────────────────────
RESUME_STRONG = """
Name: Priya Sharma
Email: priya.sharma@email.com
LinkedIn: linkedin.com/in/priyasharma-ds

SUMMARY:
Experienced Senior Data Scientist with 6 years of experience building 
production-grade ML systems. Strong background in NLP, deep learning, and MLOps.

EXPERIENCE:

Senior Data Scientist | Flipkart AI Labs | 2021 – Present (3 years)
- Led a team of 4 data scientists to build a real-time recommendation engine 
  using collaborative filtering and XGBoost, increasing CTR by 23%.
- Deployed PyTorch-based NLP models for product review sentiment analysis 
  serving 10M+ users daily using Docker and Kubernetes.
- Built end-to-end MLflow pipelines integrated with AWS SageMaker for model 
  versioning, training, and deployment.
- Designed A/B testing frameworks to validate ML model performance in production.

Data Scientist | Myntra | 2018 – 2021 (3 years)
- Developed image classification models using TensorFlow and CNNs for fashion 
  product categorization (95% accuracy).
- Automated ETL pipelines with Apache Spark on GCP for processing 50GB+ daily.
- Created Tableau dashboards for business stakeholders reducing reporting time by 40%.

EDUCATION:
M.Tech – Computer Science | IIT Bombay | 2018

SKILLS:
- Languages: Python (7 years), SQL, Scala
- ML/DL: scikit-learn, XGBoost, LightGBM, TensorFlow, PyTorch
- MLOps: MLflow, Docker, Kubernetes, AWS SageMaker
- Cloud: AWS, GCP
- NLP: BERT, HuggingFace Transformers, LangChain
- Big Data: Apache Spark, Hadoop
- Visualization: Tableau, Matplotlib, Seaborn
- Tools: Git, Airflow, Jira

PROJECTS:
- LLM-powered Customer Support Bot using LangChain + GPT-4 (GitHub: github.com/priya/llm-bot)
- Real-time Fraud Detection System – Kafka + XGBoost + FastAPI
"""

# ─────────────────────────────────────────────────────────────
# RESUME 2: AVERAGE CANDIDATE
# ─────────────────────────────────────────────────────────────
RESUME_AVERAGE = """
Name: Rahul Mehta
Email: rahul.mehta@email.com
LinkedIn: linkedin.com/in/rahulmehta

SUMMARY:
Data Scientist with 3 years of experience in machine learning and data analysis. 
Comfortable with Python and basic ML models.

EXPERIENCE:

Data Scientist | Infosys | 2022 – Present (2 years)
- Built regression and classification models using scikit-learn for customer 
  churn prediction with 80% accuracy.
- Worked with SQL to extract and clean data from relational databases.
- Created visualizations using Matplotlib and basic Seaborn plots for weekly reports.
- Participated in one A/B test for email campaign optimization.

Data Analyst | Wipro | 2021 – 2022 (1 year)
- Performed exploratory data analysis using Pandas and NumPy.
- Created Excel dashboards and basic Python scripts for automation.

EDUCATION:
B.Tech – Information Technology | VIT University | 2021

SKILLS:
- Languages: Python (3 years), SQL
- ML: scikit-learn, basic XGBoost
- Visualization: Matplotlib, Seaborn, Excel
- Tools: Git, Jupyter Notebook

PROJECTS:
- House Price Prediction – Linear Regression (Kaggle competition, top 40%)
- Customer Segmentation – K-Means clustering
"""

# ─────────────────────────────────────────────────────────────
# RESUME 3: WEAK CANDIDATE
# ─────────────────────────────────────────────────────────────
RESUME_WEAK = """
Name: Amit Verma
Email: amit.verma@email.com

SUMMARY:
Fresh graduate interested in data science. Completed some online courses 
and built a few hobby projects.

EXPERIENCE:

Intern | Small Startup | 2023 (3 months)
- Helped with basic data entry and Excel spreadsheet work.
- Wrote a few Python scripts for data cleaning.

EDUCATION:
B.Sc – Mathematics | Delhi University | 2023

SKILLS:
- Python (basics – 6 months)
- Excel
- Basic statistics

PROJECTS:
- Titanic survival prediction (Kaggle tutorial)
- Basic linear regression on a housing dataset
"""

# ─────────────────────────────────────────────────────────────
# CANDIDATE METADATA (for display)
# ─────────────────────────────────────────────────────────────
CANDIDATES = [
    {"name": "Priya Sharma",  "type": "Strong Candidate",  "resume": RESUME_STRONG},
    {"name": "Rahul Mehta",   "type": "Average Candidate", "resume": RESUME_AVERAGE},
    {"name": "Amit Verma",    "type": "Weak Candidate",    "resume": RESUME_WEAK},
]
