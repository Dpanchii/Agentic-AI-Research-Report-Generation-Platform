# AI Finance Assistance Agent

## Overview

An AI-powered finance assistance agent that understands finance-related queries and provides intelligent responses using LLMs, tool calling, web search, and financial APIs.

## Core Functionalities

- AI-powered finance assistance
- Natural-language query understanding
- Web search for current financial information
- Tool calling for task-specific operations
- Financial calculations
- Retrieval of financial information through APIs
- Context-aware response generation

## Technologies Used

- **Python** – Core development
- **Google ADK** – Agent development and orchestration
- **Groq** – LLM inference
- **Qwen** – Language model
- **LiteLLM** – LLM integration
- **Web Search** – Current information retrieval
- **Financial APIs** – External financial data
- **Tool Calling** – Task-specific tool execution

## Run the Project Locally

Follow these steps to run the **AI Finance Assistance Agent** on your local machine.

### 1. Clone the Repository

Open your terminal and clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/AI-Finance-Assistance-Agent.git
```

Navigate to the project directory:

```bash
cd AI-Finance-Assistance-Agent
```

### 2. Create a Virtual Environment

Create a Python virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment:

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 3. Install Required Dependencies

Install all required Python packages:

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file from the provided example:

```bash
cp .env.example .env
```

Open the `.env` file and add your required API credentials:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Add any other API keys required by the tools or financial APIs used in the project.

> **Important:** Never commit your `.env` file or API keys to GitHub.

### 5. Start the Application

Make sure the virtual environment is activated and run:

```bash
adk web
```

Google ADK will start the local web interface and display a URL in the terminal.

Open the displayed URL in your browser to access the **AI Finance Assistance Agent**.

### 6. Test the Agent

Enter a finance-related query in the ADK web interface.

For example:

```text
What is the current price of Apple stock?
```

or:

```text
Calculate the return if I invest ₹50,000 at 7% for 3 years.
```

The agent will process the query, determine whether a tool, web search, financial API, or direct LLM response is required, and then generate the final answer.

### 7. Stop the Application

When you want to stop the application, return to the terminal and press:

```text
Ctrl + C
```

### 8. Deactivate the Virtual Environment

After finishing the project:

```bash
deactivate
```

### Complete Command Sequence

For a quick setup, the main commands are:

```bash
git clone https://github.com/YOUR_USERNAME/AI-Finance-Assistance-Agent.git
cd AI-Finance-Assistance-Agent

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt

cp .env.example .env
# Add your API keys to .env

adk web
```


  
