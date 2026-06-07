# PROJECT 3

# AI RECOMMENDATION LOGIC

### Skill-Based Career Recommendation System

## Introduction

This project implements a simple recommendation system that suggests suitable technology career roles based on a user's skills and interests. The system uses text similarity techniques to compare user input with predefined job requirements and returns the most relevant matches.

## Objective

* Build a basic recommendation engine.
* Accept user preferences as input.
* Compare user skills with available job roles.
* Display the most relevant recommendations.

## Technologies Used

* Python 3
* Pandas
* Scikit-learn
* TF-IDF Vectorizer
* Cosine Similarity

## Project Description

The program collects at least three skills from the user and creates a skill profile. A dataset containing different job roles and their required skills is loaded into the system.

Using TF-IDF vectorization, both the user profile and job skill sets are converted into numerical form. Cosine Similarity is then applied to measure how closely the user's skills match each job role.

Finally, the system ranks the results and displays the top three recommendations with their matching percentages.

## Features

* Accepts user skill inputs.
* Supports dataset loading with backup sample data.
* Uses TF-IDF for text processing.
* Calculates similarity scores automatically.
* Displays the top matching career options.

## How to Run

1. Install the required Python libraries.
2. Open the project folder.
3. Run the program:

```bash id="ewk18m"
python "Project 3.py"
```

## Sample Output

```text id="2lmjff"
--- Tech Stack Recommender ---

Skill 1: Python
Skill 2: SQL
Skill 3: Machine Learning

--- TOP 3 MATCHES ---

> Data Scientist (95.0%)
> Backend Developer (62.0%)
> Cloud Architect (45.0%)
```

## Conclusion

This project demonstrates the basic working of an AI recommendation system using similarity-based matching techniques. It combines user preferences with machine learning concepts to generate meaningful suggestions. The project provides practical experience in recommendation logic and serves as a foundation for more advanced AI applications.
