*# 🩵 LUMORA AI*

*### Autonomous Web Research \& Intelligence Briefing Agent*



*\*\*Explore. Analyze. Understand.\*\**



*LUMORA AI is an AI-powered autonomous web research platform that investigates companies, market trends, industries, technologies, and news topics using a multi-agent architecture.*



*It transforms information collected from the web into structured, insightful, and professionally formatted intelligence briefs.*



*## ✨ Features*



*- 🔍 \*\*Autonomous Web Research:\*\* Research topics using live web search.*

*- 🤖 \*\*Multi-Agent Architecture:\*\* Specialized AI agents collaborate on research and report generation.*

*- 🧠 \*\*Intelligent Analysis:\*\* Identify trends, opportunities, risks, and insights.*

*- ✍️ \*\*Automated Report Writing:\*\* Generate structured intelligence briefs.*

*- 📚 \*\*Source References:\*\* Include references to researched sources.*

*- 📊 \*\*Research Insights:\*\* Organize findings into meaningful sections.*

*- 💾 \*\*Research Management:\*\* Store and manage research information.*



*## 🏗️ Architecture*



*LUMORA AI uses a multi-agent workflow:*



*1. \*\*Orchestrator Agent:\*\* Coordinates research activities.*

*2. \*\*Researcher Agent:\*\* Collects information from web sources.*

*3. \*\*Analyst Agent:\*\* Evaluates findings and identifies insights.*

*4. \*\*Writer Agent:\*\* Produces the final intelligence brief.*



*### Workflow*



*User Query → Orchestrator → Researcher → Analyst → Writer → Intelligence Brief*



*## 🛠️ Technology Stack*



*| Component | Technology |*

*|---|---|*

*| Programming Language | Python |*

*| Backend | FastAPI |*

*| Agent Framework | CrewAI |*

*| LLM Providers | Groq / OpenAI |*

*| Web Research | Tavily / Search APIs |*

*| Frontend | HTML, CSS, JavaScript |*

*| Database | SQLite |*

*| API Server | Uvicorn |*



*## 📁 Project Structure*



*```text*

*lumora/*

*│*

*├── backend/*

*│   ├── agents.py*

*│   ├── db.py*

*│   ├── main.py*

*│   ├── tools.py*

*│   └── requirements.txt*

*│*

*├── frontend/*

*│   └── index.html*

*│*

*├── static/*

*│   └── index.html*

*│*

*├── app.py*

*├── requirements.txt*

*├── .env.example*

*├── .gitignore*

*└── README.md*

*```*



*## ⚙️ Installation \& Setup*



*### Prerequisites*



*- Python 3.10–3.13*

*- Git*

*- API keys for the configured AI and web-search providers.*



*### 1. Clone the repository*



*```bash*

*git clone https://github.com/YOUR\_USERNAME/lumora-ai.git*

*```*



*### 2. Navigate to the project*



*```bash*

*cd lumora-ai*

*```*



*### 3. Create a virtual environment*



*```bash*

*python -m venv .venv*

*```*



*### 4. Activate the environment*



*\*\*Windows:\*\**



*```powershell*

*.venv\\Scripts\\activate*

*```*



*### 5. Install dependencies*



*```bash*

*pip install -r requirements.txt*

*```*



*### 6. Configure environment variables*



*Copy the example environment file:*



*```powershell*

*Copy-Item .env.example .env*

*```*



*Add your API keys to `.env` using the variable names specified in `.env.example`.*



*### 7. Run the application*



*```bash*

*uvicorn app:app --reload*

*```*



*Open your browser:*



*http://localhost:8000*



*## 🔐 Environment Variables*



*Configure the required API credentials in your `.env` file.*



*- Groq API Key*

*- OpenAI API Key*

*- Tavily API Key*



*\*\*Important:\*\* Never upload your `.env` file or expose API credentials publicly.*



*## 🎯 Project Goal*



*The goal of LUMORA AI is to simplify web research through autonomous AI agents, helping users transform scattered online information into meaningful, organized, and actionable intelligence.*



*## 🚀 Future Enhancements*



*- Advanced competitor intelligence.*

*- Automated market trend monitoring.*

*- PDF and Markdown report exports.*

*- Research history and saved reports.*

*- Real-time agent execution tracking.*

*- Customizable research depth.*



*## 👩‍💻 Author*



*Developed as an AI-powered research and intelligence project.*



*\*\*LUMORA AI — Explore. Analyze. Understand.\*\**

