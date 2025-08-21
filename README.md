# LangChain Project

This project demonstrates the use of LangChain agents through a FastAPI backend and a simple web-based frontend. It includes implementations for utilizing built-in tools such as `llm-math` and `Wikipedia`, as well as a user-friendly interface for interacting with the LangChain agent.

## Project Structure

- `app.py`: FastAPI backend that processes user questions and returns responses using LangChain agents.
- `index.html`: Frontend web application for submitting questions and displaying responses.
- `requirements.txt`: Lists all necessary Python libraries for the project.
- `Dockerfile`: Configuration for containerizing the application.
- `README.md`: Documentation for the project.

## Setup Instructions

### **1. Clone the Repository**
```sh
git clone <repository-url>
cd langchain-project
```

2. Create a Virtual Environment (Optional but Recommended)
```sh
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
```

3. Install Dependencies
```sh
pip install -r requirements.txt
```

4. Run the FastAPI Backend
```sh
uvicorn app:app --host 0.0.0.0 --port 5000
```

5. Open the Frontend
Open the index.html file in your browser.
Alternatively, serve it using Python's HTTP server:

```sh
python -m http.server 8000
```

Then navigate to http://localhost:8000 in your browser.

6. Interact with the Application
Type your question in the input box and click Submit.
The response will be displayed below the input box.

'-------------------------------------------------------------------------------'

Docker Instructions
1. Build the Docker Image
```sh
docker build -t langchain-fastapi .
```

2. Run the Docker Container
```sh
docker run -p 5000:5000 langchain-fastapi
```

3. Access the Application

Backend: http://localhost:5000
Frontend: Open index.html in your browser.

