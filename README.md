\# AI Career Agent



An AI-powered career recommendation system that helps job seekers discover relevant opportunities based on their skills and interests.



\## Features



\- \*\*Conversational AI Agent:\*\* Interact with an AI career assistant.

\- \*\*Semantic Job Search:\*\* Retrieve relevant jobs using sentence-transformer embeddings.

\- \*\*Skill Extraction:\*\* Identify technical skills from job descriptions.

\- \*\*Job Matching:\*\* Match candidate skills against required and preferred job skills.

\- \*\*Match Scores:\*\* Display job compatibility scores and missing skills.

\- \*\*Live Job Integration:\*\* Retrieve job listings from the Remotive API.

\- \*\*LinkedIn Search:\*\* Generate targeted LinkedIn job-search links.



\## Tech Stack



\- Python

\- FastAPI

\- SQLite

\- Sentence Transformers

\- OpenRouter

\- Docker

\- Remotive API



\## Project Structure



```text

ai-career-agent/

├── agent.py

├── db.py

├── embed\_jobs.py

├── eval.py

├── live\_jobs.py

├── llm\_client.py

├── main.py

├── search.py

├── seed.py

├── skill\_extractor.py

├── test\_main.py

├── requirements.txt

├── Dockerfile

└── .gitignore

```



\## Setup and Run



1\. Clone the repository:



```bash

git clone https://github.com/nikshitha-talagama/ai-career-agent.git

cd ai-career-agent

```



2\. Create and activate a virtual environment:



```bash

py -m venv venv

```



Windows PowerShell:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



3\. Install dependencies:



```bash

pip install -r requirements.txt

```



4\. Configure your environment variables in a `.env` file. Add your OpenRouter API key and model configuration.



5\. Start the FastAPI server:



```bash

uvicorn main:app --reload

```



6\. Open the API documentation:



```text

http://127.0.0.1:8000/docs

```



\## Evaluation



The project includes an evaluation script (`eval.py`) for testing semantic job retrieval and ranking.



\## Future Improvements



\- Expand job sources and listing coverage.

\- Improve personalized recommendations.

\- Add a user-facing frontend.

\- Improve ranking and recommendation evaluation.



\## Author



\*\*nikshitha-talagama\*\*

