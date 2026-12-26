
# 🤖 Smart AI Personal Assistant – AI Agent

An intelligent AI-powered personal assistant built using **Python, Groq LLM, Function Calling, Streamlit, and SQLite**.

This project demonstrates how an AI Agent can understand user instructions, decide which tools to use, execute actions, process results, and provide meaningful responses.

Developed as part of my **Codomax Generative AI Internship – Module 05: AI Agents, Tools & Automation**.

---

## 🚀 Project Overview

Unlike a traditional chatbot that only generates text responses, this AI Agent can perform practical tasks using external tools and functions.

The agent understands a user's request, selects the appropriate tool, executes the function, and returns the result.

### 🔄 How It Works

```text
       User Input
           |
           v
    AI Agent (Groq LLM)
           |
           v
    Understand the Task
           |
           v
     Decide Which Tool
           |
           v
      Execute Tool
           |
     +-----+------+
     |     |      |
     v     v      v
 Calculator Weather SQLite
     |     |      |
     +-----+------+
           |
           v
    Process Tool Result
           |
           v
     AI Agent Response
           |
           v
       User Output
```

---

## ✨ Features

- **AI-Powered Conversations:** Understands natural language instructions using Groq LLM.
- **Calculator Tool:** Performs addition, subtraction, multiplication, and division.
- **Weather Information:** Retrieves current weather information for a given city using the Open-Meteo API.
- **Task Management:** Creates, views, and completes tasks using an SQLite database.
- **Function Calling:** Automatically selects and executes appropriate tools based on user requests.
- **Multi-Step Workflows:** Can use multiple tools to complete a single request.
- **Conversation History:** Maintains conversation context during the current Streamlit session.
- **Interactive UI:** Provides a simple chat-based interface using Streamlit.
- **Persistent Task Storage:** Stores tasks in SQLite, so they remain available after restarting the application.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | LLM-powered reasoning and tool calling |
| GPT-OSS 120B | Language model |
| Streamlit | Interactive web interface |
| SQLite | Local task database |
| Open-Meteo API | Weather information |
| Requests | API communication |
| Python-dotenv | Environment variable management |

---

## 📁 Project Structure

```text
Smart-AI-Agent/
│
├── app.py              # Streamlit user interface
├── agent.py            # AI agent and tool-calling logic
├── tools.py            # Calculator, weather and task tools
├── database.py         # SQLite database operations
│
├── requirements.txt    # Project dependencies
├── .env                # API key configuration
├── .gitignore          # Files excluded from Git
│
└── agent.db            # SQLite database (created automatically)
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Smart-AI-Agent.git
```

### 2. Navigate to the Project Folder

```bash
cd Smart-AI-Agent
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Groq API Key

Create a `.env` file in the project root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Get an API key from:

https://console.groq.com/keys

**Important:** Never upload your actual API key to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the local application in your browser:

```text
http://localhost:8501
```

---

## 🧰 Available AI Agent Tools

| Tool | Description | Example |
|---|---|---|
| Calculator | Performs mathematical calculations | Calculate 45000 multiplied by 5 |
| Weather | Fetches current weather information | What is the weather in Chennai? |
| Create Task | Saves a task in SQLite | Add a task to complete my project |
| View Tasks | Displays saved tasks | Show all my tasks |
| Complete Task | Updates a task's status | Mark task number 1 as completed |

---

## 🧪 Test Cases

The following test cases can be used to evaluate the AI Agent.

| Test Case | User Input | Expected Result |
|---|---|---|
| Calculator | Calculate 45000 multiplied by 5 | Returns 225000 |
| Addition | Add 2500 and 3500 | Returns 6000 |
| Weather | Find the current weather in Chennai | Displays weather information |
| Create Task | Save a task called Complete my AI project | Saves the task in SQLite |
| View Tasks | Show all my tasks | Displays saved tasks |
| Complete Task | Mark task number 1 as completed | Updates task status |
| Multi-Step | Calculate the cost of 4 laptops at ₹55,000 each and save a task with the total amount | Calculates ₹2,20,000 and saves a task |
| Error Handling | Divide 100 by 0 | Handles division-by-zero error |
| Invalid Input | Find weather in an invalid city | Handles unavailable location |
| General Conversation | Hello, how are you? | Provides a normal conversational response |

---

## 🧠 Key Concepts Learned

Through this project, I explored and implemented:

- AI Agents vs Traditional Chatbots
- Agent Decision-Making and Execution Loops
- Function Calling and Tool Integration
- LLM API Integration
- Tool Selection and Execution
- Multi-Step Agent Workflows
- Conversation State Management
- SQLite Database Integration
- External API Integration
- Error Handling and Tool Validation
- Building AI Applications with Streamlit

---

## 🔮 Future Improvements

- Implement long-term conversational memory.
- Add more external tools and API integrations.
- Introduce user confirmation before executing important actions.
- Integrate LangGraph for advanced agent workflows.
- Add user authentication and personalized task management.
- Deploy the application online.

---

## 👨‍💻 Author

**Adhi Narayan**

Generative AI Intern – Codomax

---

## 📌 Acknowledgement

Developed as part of the **Codomax Generative AI Internship – Module 05: AI Agents, Tools & Automation**.

This project helped me understand how LLMs can move beyond generating text and interact with tools to perform real-world tasks.

---

⭐ If you find this project interesting, consider giving this repository a star!
