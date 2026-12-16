# 🔬 RESEARCHOVA AI
### Research Smarter. Discover Deeper.

**An Intelligent Multi-Agent AI Research System Powered by LangChain**

<img width="950" height="474" alt="Screenshot 2026-12-16 110138" src="https://github.com/user-attachments/assets/206c65fb-6c1c-416a-8169-468d4f9e0fd2" />
<img width="948" height="473" alt="Screenshot 2026-12-16 110214" src="https://github.com/user-attachments/assets/1d96a82f-a10d-4df5-823a-0bf2e346ae89" />



RESEARCHOVA AI is an intelligent research automation platform that
leverages Generative AI, LangChain, and a collaborative multi-agent
architecture to streamline the research process.

The system integrates specialized AI agents to search for information,
extract relevant content, generate comprehensive research reports,
and critically evaluate the generated results.

Built with Python and Streamlit, RESEARCHOVA AI provides an interactive
interface for conducting AI-powered research efficiently.

---

## 🌟 Key Features

- 🔍 **Intelligent Web Research**
  - Searches for relevant information from online sources.
  - Collects research material using AI-powered search tools.

- 📄 **Automated Content Extraction**
  - Identifies relevant web resources.
  - Extracts detailed information for further analysis.

- ✍️ **AI-Powered Report Generation**
  - Converts collected research into structured reports.
  - Generates summaries, insights, and key findings.

- 🧐 **Automated Research Evaluation**
  - Reviews generated reports.
  - Provides feedback to assess research quality.

- ⚡ **Multi-Agent Collaboration**
  - Uses four specialized AI components.
  - Organizes research into a sequential workflow.

- 📥 **Downloadable Research Reports**
  - Allows users to download generated reports in Markdown format.

- 🎨 **Interactive Streamlit Interface**
  - Modern dark-themed dashboard.
  - Real-time research pipeline status.
  - Expandable agent outputs.

---

## 🧠 Multi-Agent Architecture

RESEARCHOVA AI follows a sequential multi-agent workflow.

### Research Pipeline

```text
                  ┌─────────────────────┐
                  │      USER INPUT     │
                  │    Research Topic   │
                  └──────────┬──────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │   🔍 SEARCH AGENT   │
                  │  Information Search │
                  └──────────┬──────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │   📄 READER AGENT   │
                  │ Content Extraction  │
                  └──────────┬──────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │   ✍️ WRITER CHAIN   │
                  │  Report Generation  │
                  └──────────┬──────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │   🧐 CRITIC CHAIN   │
                  │  Report Evaluation  │
                  └──────────┬──────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │    FINAL OUTPUT     │
                  │ Report + Feedback   │
                  └─────────────────────┘
```

---

## 🤖 AI Agents Explained

### 1. 🔍 Search Agent

The Search Agent initiates the research process.

**Responsibilities:**
- Understand the research topic.
- Search for relevant online information.
- Gather useful research resources.
- Forward search results to the Reader Agent.

**Technology:** LangChain and Tavily Search API.

### 2. 📄 Reader Agent

The Reader Agent processes information collected during searching.

**Responsibilities:**
- Identify relevant URLs.
- Extract detailed webpage content.
- Collect information for report generation.
- Provide extracted content to the Writer Chain.

**Technology:** LangChain and web content extraction tools.

### 3. ✍️ Writer Chain

The Writer Chain generates a structured research report.

**Responsibilities:**
- Analyze collected information.
- Organize important findings.
- Generate a comprehensive research report.
- Present information in a readable format.

**Technology:** LangChain and Large Language Models.

### 4. 🧐 Critic Chain

The Critic Chain evaluates the generated research report.

**Responsibilities:**
- Review report quality.
- Evaluate clarity and relevance.
- Identify potential improvements.
- Generate feedback on the report.

**Technology:** LangChain and Large Language Models.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core application development |
| Streamlit | Interactive web application |
| LangChain | LLM integration and agent workflows |
| Large Language Models | AI reasoning and report generation |
| Tavily API | AI-powered web search |
| Web Scraping Tools | Content extraction |
| Git & GitHub | Version control |
| Streamlit Community Cloud | Application deployment |

---

## 📁 Project Structure

```text
RESEARCHOVA-AI/
│
├── app.py
│   └── Streamlit user interface
│
├── agents.py
│   └── AI agents and LangChain workflows
│
├── tools.py
│   └── Search and content extraction tools
│
├── requirements.txt
│   └── Python dependencies
│
├── .gitignore
│   └── Files excluded from Git
│
└── README.md
    └── Project documentation
```

---

## ⚙️ Installation and Setup

### Prerequisites

Before running the project, ensure you have:

- Python installed
- Git installed
- VS Code or another Python IDE
- Required API credentials
- Internet connectivity

### Step 1: Clone the Repository

```bash
git clone https://github.com/Vivek-singh1224/RESEARCHOVA-AI.git
```

### Step 2: Navigate to the Project Directory

```bash
cd RESEARCHOVA-AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure Environment Variables

Create a `.env` file in the project root directory.

Example:

```env
OPENAI_API_KEY=your_api_key
TAVILY_API_KEY=your_tavily_api_key
MODEL_NAME=your_model_name
```

**Note:** Variable names and model configuration must match
the implementation in `agents.py` and `tools.py`.

Never upload your actual API keys to GitHub.

### Step 7: Run the Application

```bash
python -m streamlit run app.py
```

### Step 8: Open the Application

Visit:

```text
http://localhost:8501
```

---

## 🚀 How to Use RESEARCHOVA AI

### Step 1: Enter a Research Topic

Enter the subject you want to research.

**Example:**

```text
Recent Advancements in Generative AI
```

### Step 2: Start the Research Pipeline

Click:

**⚡ Run Research Pipeline**

### Step 3: Search Agent Execution

The Search Agent searches for relevant research information.

### Step 4: Reader Agent Execution

The Reader Agent extracts detailed content from selected sources.

### Step 5: Writer Chain Execution

The Writer Chain generates a structured research report.

### Step 6: Critic Chain Execution

The Critic Chain evaluates the generated report and provides feedback.

### Step 7: View and Download Results

The application displays:

- Search Agent Output
- Reader Agent Output
- Final Research Report
- Critic Feedback

Users can download the generated research report as a Markdown file.

---

## 🌐 Deployment

RESEARCHOVA AI can be deployed using Streamlit Community Cloud.

### Deployment Steps

1. Push the project to GitHub.
2. Visit https://share.streamlit.io
3. Sign in using GitHub.
4. Select the RESEARCHOVA-AI repository.
5. Choose the `main` branch.
6. Set the application entry point to `app.py`.
7. Configure required API credentials using Streamlit Secrets.
8. Click Deploy.

Once deployment succeeds, Streamlit provides a shareable application URL.

**Important:** API credentials must be configured securely in the
deployment environment.

---

## 💡 Example Research Topics

RESEARCHOVA AI can be used to explore topics such as:

- Generative AI and Agentic AI
- Large Language Models
- Quantum Computing
- Artificial Intelligence in Healthcare
- Cybersecurity Trends
- Climate Change and Sustainability
- Renewable Energy Technologies
- Financial Technology Innovations
- Robotics and Automation
- Emerging Technologies

---

## 🎯 Project Objectives

The primary objectives of RESEARCHOVA AI are:

1. Automate repetitive research activities.
2. Reduce manual information collection.
3. Demonstrate collaborative AI-agent workflows.
4. Generate structured research reports.
5. Improve research accessibility through an intuitive interface.
6. Integrate web search, content extraction, and LLM reasoning.

---

## ⚠️ Limitations

- Research quality depends on the availability and reliability of sources.
- Some websites restrict automated content extraction.
- LLM-generated reports may contain inaccuracies.
- External API usage may involve costs or rate limits.
- Research findings should be independently verified before use
  in critical decisions.

---

## 🔮 Future Enhancements

Potential improvements include:

- 📚 Retrieval-Augmented Generation (RAG)
- 🧠 Persistent research memory
- 🔄 Automated report refinement
- 📊 Interactive research visualizations
- 📄 PDF report generation
- 🔗 Improved source citations
- 💬 Conversational research assistant
- 🤝 Advanced multi-agent orchestration
- 📁 Research history management
- 📈 Research quality scoring dashboard

---

## 👨‍💻 Developer

**Vivek Singh**

GitHub: https://github.com/Vivek-singh1224

Project Repository:
https://github.com/Vivek-singh1224/RESEARCHOVA-AI

---

## ⭐ Support

If you find this project useful, consider giving the repository a star ⭐.

Feedback, suggestions, and contributions are welcome.

---

<div align="center">

### 🔬 RESEARCHOVA AI

**Research Smarter. Discover Deeper.**

*An Intelligent Multi-Agent AI Research System Powered by LangChain*

**Built with Python | LangChain | Streamlit | Generative AI**

</div>
