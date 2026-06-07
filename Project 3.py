import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Try to load the dataset, fallback to dummy data if it's missing
try:
    df = pd.read_csv('raw_skills.csv')
except FileNotFoundError:
    print("Couldn't find 'raw_skills.csv'. Using sample data for now...\n")
    df = pd.DataFrame({
        'Job_Role': ['DevOps', 'Cloud Architect', 'Sys Admin', 'Backend Dev', 'Data Scientist', 'Frontend Dev'],
        'Skills': [
            'AWS Docker Kubernetes CI/CD Linux Automation', 
            'Python Cloud Automation AWS Azure Networking', 
            'Linux Networking Automation Bash Security', 
            'Java Python SQL APIs Nodejs Databases', 
            'Python SQL Machine Learning Data Analysis Pandas',
            'HTML CSS JavaScript React Web Design'
        ]
    })

print("--- Tech Stack Recommender ---")
print("Enter at least 3 skills or tools you know (or want to learn):\n")

skills = []
# Make sure they actually enter at least 3 things to get a good match
while len(skills) < 3:
    skill = input(f"Skill {len(skills) + 1}: ").strip()
    if skill:
        skills.append(skill)
    else:
        print("Can't be empty, try again.")

profile = " ".join(skills)
print(f"\nAwesome, searching matches for: {profile}\n")

# Set up TF-IDF and map everything to vectors
vec = TfidfVectorizer()
item_vecs = vec.fit_transform(df['Skills'])
user_vec = vec.transform([profile])

# Calculate similarity (returns a 2D array, so we just grab the first row)
scores = cosine_similarity(user_vec, item_vecs)[0]
df['score'] = scores

# Sort by highest score and grab the top 3
top_matches = df.sort_values(by='score', ascending=False).head(3)

print("--- TOP 3 MATCHES ---")
for _, row in top_matches.iterrows():
    match_pct = round(row['score'] * 100, 1)
    
    if match_pct > 0:
        print(f"> {row['Job_Role']} ({match_pct}%)")
        print(f"  Required: {row['Skills']}\n")
    else:
        print("> No good matches found for those specific skills.")
        break