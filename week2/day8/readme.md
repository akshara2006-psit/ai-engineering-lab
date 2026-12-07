# Day 08 – Prompt Chaining with LLMs

## Overview

Today's learning focuses on **Prompt Chaining**, a technique in which a complex task is divided into multiple smaller steps, where the output of one LLM call becomes the input to the next.

Using Python and the Groq API, I built a resume and job description matching system that extracts candidate skills, identifies required job skills, and evaluates how well the candidate matches the job requirements.

The implementation uses multiple sequential LLM calls to complete the overall task.

## Concepts Covered

- **Prompt Chaining:** Breaking a complex task into smaller, connected prompts.
- **LLM Integration:** Using the Groq API to communicate with a Large Language Model.
- **System Prompts:** Defining the role and instructions for the LLM.
- **User Prompts:** Passing resume and job description data to the model.
- **Sequential Execution:** Executing multiple LLM calls in a specific order.
- **Output Reusability:** Passing the output of one step as input to another.
- **Resume Skill Extraction:** Extracting skills from candidate resumes.
- **Job Description Analysis:** Identifying skills required for a job role.
- **Candidate Matching:** Comparing extracted candidate skills with job requirements.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | LLM integration |
| Llama 3.3 70B Versatile | Language model |
| python-dotenv | Environment variable management |
| `os` | Accessing environment variables |
| `time.sleep()` | Adding delays between API calls |

## Understanding Prompt Chaining

The project divides resume evaluation into three sequential steps.

### Step 1: Resume Skill Extraction

The first LLM call analyzes the candidate's resume and extracts only the skills mentioned in it.

**Input:** Candidate resume

**Output:** Comma-separated candidate skills.

Example:

```text
Python, FastAPI, MySQL, Docker, REST APIs, Git
```

### Step 2: Job Description Skill Extraction

The second LLM call analyzes the job description and extracts the required skills.

**Input:** Job description

**Output:** Comma-separated job requirements.

Example:

```text
Python, FastAPI, Django, PostgreSQL,
Docker, AWS, REST APIs
```

### Step 3: Candidate and Job Matching

The third LLM call receives the outputs from the previous two steps.

It compares candidate skills with job requirements and generates:

- A match score between 1 and 100.
- A short verdict about the candidate's suitability for the role.

## Project Workflow

```text
          Resume
             |
             v
    Step 1: Resume Skill
          Extraction
             |
             v
      Candidate Skills
             |
             |
             v
        Step 3: Matching
             ^
             |
        JD Skills
             ^
             |
    Step 2: JD Skill
          Extraction
             ^
             |
       Job Description
             |
             v
       Final Match Score
        and Verdict
```

## Example Input

### Job Description

```text
Role: Backend Python Developer

Requirements:
- Python
- FastAPI or Django
- PostgreSQL
- Docker
- AWS
- REST APIs
- 2+ years of experience
```

### Candidate Resume

```text
Name: Rahul Sharma

Experience:
3 years as a Software Developer.

Skills:
Python, FastAPI, MySQL, Docker,
REST APIs, Git

Projects:
Built a food delivery backend using
FastAPI and MySQL.

Deployed applications using Docker.
```

## Learning Outcomes

Through this exercise, I learned:

- How to divide a complex LLM task into smaller steps.
- How to create reusable functions for individual LLM operations.
- How to pass one LLM response into another prompt.
- How to extract information from resumes and job descriptions.
- How to compare candidate skills with job requirements.
- How sequential LLM calls can work together to solve a larger problem.

## Future Improvements

- Use Pydantic to validate outputs at every stage.
- Include experience and educational qualifications in the matching process.
- Introduce structured JSON responses instead of plain text.
- Improve the scoring mechanism using predefined evaluation criteria.
- Add error handling and retry mechanisms for failed API calls.
- Build a more comprehensive resume evaluation pipeline.

---

**Day 08 | AI Engineering Lab**

Learning to design multi-step LLM workflows using Prompt Chaining and Python.