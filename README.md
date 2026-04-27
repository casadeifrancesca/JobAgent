
# JobAgent

JobAgent is an intelligent automation tool designed to streamline the search and analysis of job and PhD vacancies. It combines the power of Tavily for targeted web searching, Firecrawl for clean markdown scraping, and Gemini 3 Flash (via AI Studio) for personalized candidate-to-job matching.

The project is designed to be fully customizable. By modifying external configuration files, you can adapt the agent to any professional profile, geographic preference, or specific industry without ever touching the underlying Python code.

🧩 **Key Features**

- **Multi-Platform Search**: Automatically scans LinkedIn, Euraxess, and any domain specified in your configuration (e.g., .edu for academic positions).
- **Intelligent Scraping**: Uses Firecrawl to bypass web noise and extract clean markdown text from job posts, ensuring the AI receives only relevant information.
- **Scoring**: Powered by Gemini 3 Flash to analyze every post based on a fully customizable profile, including specific skills and education.
- **Flexible Filtering**: Built-in logic to prioritize or penalize positions based on user-defined geographic and professional preferences.
-** Dual Mode**:
    - **search**: Discover new links on the fly using Tavily based on custom queries.
    - **list**: Batch-process a specific list of URLs from a local file.
- **CSV Export**: Generates an ordered list of opportunities ranked by Match Score in a .csv file for easy tracking.

🧩 **Prerequisites**

- Python 3.10+
- WSL (if running on Windows)
- API Keys for:
    - Google AI Studio (Gemini 3 Flash)
    - Tavily AI
    - Firecrawl

🧩 **Installation**

1. **Clone the repository**:

```bash
git clone [https://github.com/your-username/JobAgent.git](https://github.com/your-username/JobAgent.git)
cd JobAgent
```

2. **Install dependencies**:

```bash
pip install -U google-generativeai firecrawl-py tavily-python python-dotenv
```

3. **Setup Environment Variables**:

Create a .env file in the root directory and add your keys:

```Plaintext
GOOGLE_API_KEY=your_gemini_key
TAVILY_API_KEY=your_tavily_key
FIRECRAWL_API_KEY=your_firecrawl_key
```

🧩 **Configuration**

The agent is driven by three external files that allow for full personalization:

- **profile.txt**: Define your professional background, skills, and scoring preferences here. The agent reads this file to build its evaluation logic.

- **platforms.txt**: List the domains where you want the agent to search (e.g., site:linkedin.com/jobs).

- **targets.txt**: (Optional) A list of specific URLs to analyze when using the list mode.

🧩 **Usage**

The script is controlled via command-line arguments.

1️⃣ **Option 1**: Automatic Search

To search for new opportunities across the web using Tavily:

```Bash
python3 main.py --mode search --target "PhD Spain"
```

2️⃣ **Option 2**: Analyze a Custom List

To analyze specific URLs saved in a local file:

```Bash
python3 main.py --mode list --target targets.txt
```

🧩 **Project Structure**

- **main.py**: The orchestrator. Handles the logic, API coordination, and CSV generation.

- **scraper.py**: The scraping module. Uses Firecrawl to fetch and clean web content.

- **profile.txt**: External file containing user skills, experience, and scoring rules.

- **platforms.txt**: List of search domains for Tavily.

- **results.csv**: The final output file containing ranked job opportunities.

🧩**Scoring Logic**

The agent evaluates posts on a scale of 0-100 based on the instructions provided in your profile.txt:

- **Bonus**: Applied to positions matching your indicated geographic preferences or core skills.

- **Penalty**: Applied to positions requiring more experience than indicated or located in non-preferred regions.

- **Hard Filter**: If the application deadline has been extracted and has already passed, the score is automatically set to 0.
