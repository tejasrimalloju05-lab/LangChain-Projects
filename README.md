LangChain Projects

A collection of hands-on projects exploring LangChain, Large Language Models (LLMs), Prompt Engineering, and Generative AI using Python.

 About

This repository contains practical implementations of LangChain concepts and LLM-based applications. Each project focuses on understanding a particular concept through hands-on coding.

Technologies Used

- Python
- LangChain
- Mistral AI
- Large Language Models (LLMs)
- Prompt Engineering
- Generative AI

Projects

 01. Parallel Execution

**Concept:** RunnableParallel

**Description:**

This project demonstrates how to execute multiple LangChain chains simultaneously using RunnableParallel.

A single topic is passed as input, and the LLM generates three different explanations:

- Technical Perspective
- Beginner-Friendly Perspective
- Interview Perspective

**Technologies:** Python, LangChain, Mistral AI

**File:** `01_Parallel_Execution/parallel.py`

 Getting Started

Clone the Repository

```bash
git clone https://github.com/tejasrimalloju05-lab/LangChain-Projects.git
cd LangChain-Projects
```

Create a Virtual Environment

```bash
python -m venv venv
```

Activate the Environment

For Windows:

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install langchain-core langchain-mistralai python-dotenv
```

Configure API Key

Create a `.env` file in the repository root.

Add your Mistral API key:

```env
API_KEY=your_api_key
```

Keep your API key private. Never upload your `.env` file to GitHub.

Run the Project

```bash
python 01_Parallel_Execution/parallel.py
```

 Repository Structure

```text
LangChain-Projects/
|
|-- 01_Parallel_Execution/
|   |-- parallel.py
|
|-- README.md
|-- .gitignore
```

 Learning Goals

- Understanding LangChain fundamentals
- Working with Large Language Models
- Learning prompt engineering
- Building LLM-powered applications
- Exploring LangChain Expression Language (LCEL)
- Implementing practical Generative AI projects

---

More projects will be added as I continue learning and exploring LangChain.