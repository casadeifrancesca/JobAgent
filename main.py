import os
import json
import csv
import argparse
from dotenv import load_dotenv
import google.generativeai as genai
from tavily import TavilyClient
from scraper import get_job_description

# 1. Initial Configuration
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# 2. System Instructions (Profile)
SYSTEM_INSTRUCTIONS = """
Your task is to analyze job descriptions or PhD vacancies and transform them into structured data. 
For every input received, return EXCLUSIVELY a JSON object with the following fields:
1. title, 2. type, 3. company, 4. location, 5. application_deadline, 6. key_requirements, 7. match_score, 8. reasoning.

Scoring Criteria for candidate:
- Education: Master’s Degree (MSc) in Bioinformatics.
- Skills: NGS, Multi-omics, Python, R, Nextflow, Snakemake, Linux/Unix, ML, Deep Learning.
- Experience: Penalty if > 2 years required (Target: Junior/PhD).
- Geographic Modifiers: 
    * Bonus points: Positions in Europe, strong preference for Spain.
    * Penalty: Lower score for Northern Europe.
- Deadline: Extract date; if passed, score is 0.

Constraint: Return ONLY valid JSON. No conversational text.
"""

# Function that downloads text and has it analyzed by Gemini
def analyze_job(url): 
    text_content = get_job_description(url)

    if "Errore" in text_content:
        print(f"Unable to analyze {url}: {text_content}")
        return None

    model = genai.GenerativeModel(
        model_name="gemini-1.5-pro",
        system_instruction=SYSTEM_INSTRUCTIONS
    )

    try:
        print(f"Gemini is evaluating the post...")
        response = model.generate_content(
            f"Analyze this job post and provide JSON: \n\n{text_content}",
            generation_config={"response_mime_type": "application/json"}
        )
        return json.loads(response.text)
    except Exception as e:
        print(f"Gemini Error: {e}")
        return None

### Option 1: Search with Tavily 
# (Searches the internet on platforms indicated in a specific file)

# Function to support Tavily search: loads search domains from an external file
def load_platforms(filepath="platforms.txt"):
    try:
        with open(filepath, 'r') as f:
            # Reads lines, strips whitespace, and skips empty lines
            return [line.strip() for line in f.readlines() if line.strip()]
    except FileNotFoundError:
        print(f"Warning: {filepath} not found. Using default platforms.")
        return ["site:linkedin.com/jobs", "site:euraxess.ec.europa.eu"]

# Function called if --mode search: Tavily searches the indicated platforms, joins results, and removes duplicates.
def search_with_tavily(query_base):
    # Calls the function above, loads the list of sites from the file, and saves it in the platforms variable
    platforms = load_platforms("platforms.txt")
    all_links = []
    print(f"Starting automatic search for: {query_base}")
    
    for platform in platforms:
        # Build the query by combining the site and the query given as an argument
        full_query = f"{platform} {query_base}"
        
        try:
            # Security block. Tavily.search() calls the Tavily API with the following parameters
            search = tavily.search( 
                query=full_query, 
                search_depth="advanced", 
                time_range="month", # Filters results from the last month
                max_results=10 # Takes only the top 10 results per platform (to manage credits)
            )
            for res in search['results']:
                if res['url'] not in all_links:
                    all_links.append(res['url'])
        except Exception as e:
            # If the try block fails, the error is printed
            print(f"Error during search on {platform}: {e}")
            
    return all_links # These will then be passed to the scraper and Gemini
