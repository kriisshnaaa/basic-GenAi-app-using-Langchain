# LangChain + Ollama + Streamlit Chat Application

A simple Generative AI application built using **LangChain**, **Ollama**, **Gemma 2B**, and **Streamlit**. This project demonstrates how to create a chatbot interface that accepts user questions, processes them through a LangChain pipeline, and displays AI-generated responses locally using Ollama.

## 🚀 Features

* Interactive Streamlit user interface
* Local LLM inference using Gemma 2B via Ollama
* Prompt engineering using LangChain ChatPromptTemplate
* Output parsing with StrOutputParser
* LangSmith tracing support for monitoring and debugging
* Fully local execution (except LangSmith tracing)

---

## 🏗️ Tech Stack

* Python
* LangChain
* Ollama
* Gemma 2B
* Streamlit
* LangSmith
* dotenv

---

## 📂 Project Structure

```text
project/
│
├── app.py
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Environment Variables

Create a `.env` file in the project root.

```env
LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_PROJECT=your_project_name
```

These variables are used to enable LangSmith tracing and monitor chain execution.

---

## 📌 How It Works

### Step 1: Load Environment Variables

```python
from dotenv import load_dotenv
load_dotenv()
```

The application loads environment variables from the `.env` file.

---

### Step 2: Configure LangSmith Tracing

```python
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_PROJECT"]=os.getenv("LANGCHAIN_PROJECT")
os.environ["LANGCHAIN_TRACING_V2"]="true"
```

This enables LangSmith tracing so every chain execution can be monitored and debugged.

---

### Step 3: Load the LLM

```python
from langchain_ollama import ChatOllama

llm = ChatOllama(model="gemma:2b")
```

The application connects to the locally running Gemma 2B model through Ollama.

---

### Step 4: Create Prompt Template

```python
prompt = ChatPromptTemplate.from_messages([
    ("system",
     "you are a helpful assistant. Please respond to the question asked"),
    ("human",
     "Question:{question}")
])
```

The prompt consists of:

#### System Message

Defines the assistant's behavior.

```text
you are a helpful assistant
```

#### Human Message

Accepts dynamic user input.

```text
Question:{question}
```

`{question}` is a placeholder variable that gets replaced by the user's input.

Example:

```python
chain.invoke({
    "question":"What is Machine Learning?"
})
```

Generated prompt:

```text
System: you are a helpful assistant
Human: Question: What is Machine Learning?
```

---

### Step 5: Create Output Parser

```python
output_parser = StrOutputParser()
```

The parser converts the model output into a plain string.

---

### Step 6: Build the LangChain Pipeline

```python
chain = prompt | llm | output_parser
```

This creates a chain consisting of:

```text
User Input
    ↓
Prompt Template
    ↓
Gemma 2B Model
    ↓
Output Parser
    ↓
Final Response
```

The pipe operator (`|`) passes the output of one component to the next.

---

### Step 7: Streamlit User Interface

```python
st.title("Langchain GenAi app Demo With Gemma:2b")

input_text = st.text_input(
    "What question you have in your mind?"
)
```

Creates a simple web interface where users can enter questions.

---

### Step 8: Generate Response

```python
if input_text:
    st.write(
        chain.invoke({
            "question": input_text
        })
    )
```

When the user submits a question:

1. User input is inserted into the prompt.
2. Prompt is sent to Gemma 2B.
3. Model generates a response.
4. Output parser converts it to text.
5. Streamlit displays the final answer.

---

## 🔄 Complete Execution Flow

```text
User enters question
        ↓
Streamlit Text Input
        ↓
ChatPromptTemplate
        ↓
Prompt Formatting
        ↓
Gemma 2B (Ollama)
        ↓
StrOutputParser
        ↓
Streamlit Output
```

---

## ▶️ Run the Project

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start Ollama

```bash
ollama run gemma:2b
```

### Run Streamlit App

```bash
streamlit run app.py
```

---

## Example

### User Input

```text
What is Artificial Intelligence?
```

### AI Response

```text
Artificial Intelligence (AI) is a branch of computer science that enables machines to perform tasks that typically require human intelligence, such as learning, reasoning, and problem-solving.
```

---

## Learning Outcomes

Through this project, you will learn:

* LangChain fundamentals
* Prompt Templates
* Chat Models
* Output Parsers
* Chain Composition using LCEL
* Streamlit Integration
* Ollama Local LLM Deployment
* LangSmith Monitoring

---

## Future Improvements

* Conversation Memory
* Chat History
* Multiple LLM Support
* RAG Integration
* Document Question Answering
* Streaming Responses
* Custom Prompt Templates
* Deployment on Cloud Platforms

---

## Author

Krishna Gupta

B.Tech Computer Science Engineering

GLA University
