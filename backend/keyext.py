import re
import yake
from rake_nltk import Rake
import spacy

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

def clean_text(text: str) -> str:
    """Remove headings like 'About the job' and extra spaces."""
    text = re.sub(r'\b(about the job|key responsibilities|eligibility|internship details|perks and benefits)\b',
                  '', text, flags=re.IGNORECASE)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def extract_keywords(text: str, max_keywords: int = 15):
    text = clean_text(text)

    # --- YAKE ---
    yake_extractor = yake.KeywordExtractor(top=max_keywords, stopwords=None)
    yake_keywords = [kw for kw, score in yake_extractor.extract_keywords(text)]

    # --- RAKE ---
    rake_extractor = Rake()
    rake_extractor.extract_keywords_from_text(text)
    rake_keywords = [kw for kw in rake_extractor.get_ranked_phrases()[:max_keywords]]

    # --- spaCy noun chunks ---
    doc = nlp(text)
    spacy_keywords = [chunk.text.strip() for chunk in doc.noun_chunks]

    # --- Combine & clean ---
    combined = list(set(yake_keywords + rake_keywords + spacy_keywords))

    # blacklist for generic/unwanted words
    blacklist = {"job", "role", "program", "internship", "details", "perks", "benefits"}
    filtered = [
        str(kw).strip() for kw in combined
        if isinstance(kw, str) and kw.lower() not in blacklist and len(kw) > 2
    ]

    return filtered


def clean_keywords(keywords, max_words=5):
    from nltk.corpus import stopwords
    stop_words = set(stopwords.words("english"))

    cleaned = []
    seen = set()

    for kw in keywords:
        kw = str(kw).strip()
        kw_lower = kw.lower()

        # Remove phrases that are too long or too short
        if len(kw.split()) > max_words or len(kw) < 2:
            continue

        # Remove phrases starting or ending with stopwords
        words = kw_lower.split()
        if words[0] in stop_words or words[-1] in stop_words:
            continue

        # Remove boilerplate/irrelevant terms
        boilerplate = {"program overview", "part", "duration", "inc.", "students", "opportunities", "work"}
        if kw_lower in boilerplate:
            continue

        # Deduplicate overlapping phrases
        if kw_lower not in seen:
            seen.add(kw_lower)
            cleaned.append(kw)

    return cleaned




# -------------------------------
# Example usage (paste paragraph here)
if __name__ == "__main__":
    text = """
    
About the job

TalentXM, powered by BlockTXM Inc., is a next-generation AI-driven talent orchestration platform. We are redefining how talent and opportunities connect by combining AI innovation, orchestration, and future-of-work intelligence. As part of our journey, we are building the next wave of AI-powered products and workflows that will shape how organizations and talent thrive globally.


Program Overview 

The AI/ML Internship & Bootcamp Program is an 6-12week completely remote and flexible learning experience designed to blend structured mentorship, applied projects, and advanced AI/ML training. This program offers students the opportunity to learn, build, and innovate at the intersection of AI, product, and business applications.


Key Responsibilities 

    Preprocess and analyze datasets for model training
    Contribute to AI/ML model development and evaluation
    Experiment with AI-powered product features and workflows
    Research emerging AI/ML trends, tools, and architectures
    Collaborate on applied projects and capstone assignments
    Support development of scalable AI workflows and integrations

 

Learning Outcomes 

    Exposure to Machine Learning, Deep Learning, Generative AI, MLOps, and Workflow Orchestration
    Development of a portfolio of applied AI/ML projects
    Ability to translate business problems into AI-driven solutions
    Hands-on experience in AI product experimentation and orchestration

Eligibility 

    Open to graduate, undergraduate, and management students (including IIMs)
    Preferred academic backgrounds: Computer Science, Data Science, Engineering, Economics, Business Analytics, or related fields
    Strong interest in AI/ML, problem-solving, and product innovation

 

 Internship Details 

    Type: Internship / Bootcamp (Fractional Talent Role)
    Duration: Project-based (6–12 weeks depending on client engagement)
    Location: Remote / Hybrid (depending on client requirements)
    Stipend: Currently unpaid; potential for client-sponsored stipend or paid role based on performance.


Perks and Benefits 

    Certification upon successful completion
    Structured mentorship from AI/ML experts
    Hands-on live projects and capstone assignments
    Access to AI/ML tools, workflows, and curated datasets
    Networking opportunities with peers and industry professionals
    Flexible schedule to balance academics and learning
    Potential pre-placement consideration for outstanding candidates


    """

    keywords = extract_keywords(text, max_keywords=15)
    # After extracting keywords
    raw_keywords = extract_keywords(text, max_keywords=50)
    keywords = clean_keywords(raw_keywords, max_words=5)

    print("CLEAN IMPORTANT KEYWORDS / PHRASES:")
    print(keywords)

