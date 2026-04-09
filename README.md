A professional Python-based ETL (Extract, Transform, Load) pipeline that automates the collection of global news data into a local MySQL database.

🚀 Overview
This project demonstrates a modular data engineering workflow. It fetches live news data from the NewsAPI, cleans and structures it using Pandas, and persists the data into a MySQL relational database using SQLAlchemy.

🏗️ Architecture
The pipeline is divided into three distinct modules to ensure scalability and maintainability:

Extraction (extract_news.py): Communicates with the NewsAPI, handles authentication via environment variables, and manages API rate limits.

Transformation (transform_news.py): Cleans raw JSON data, handles missing values (NaN), maps API camelCase to database snake_case, and performs data type casting (String to Datetime).

Loading (load_news.py): Establishes a secure connection to MySQL and uses efficient batch-loading to append data to the production table.

🛠️ Tech Stack
Language: Python 3.12

Data Manipulation: Pandas

Database: MySQL

ORM/Driver: SQLAlchemy, PyMySQL

Security: Python-Dotenv (Environment Variable Management)

📁 Project Structure
Plaintext
Data_pipelining/
├── .env                # API Keys & DB Credentials (Hidden)
├── venv/               # Isolated Virtual Environment
├── extract_news.py     # Stage 1: API Extraction logic
├── transform_news.py   # Stage 2: Data Cleaning & Formatting
├── load_news.py        # Stage 3: MySQL Database Loading
└── main.py             # Pipeline Orchestrator

⚙️ Setup & Installation
Clone the repository.

Create a virtual environment: python -m venv venv.

Install dependencies: pip install -r requirements.txt.

Configure your .env file with NEWS_API_KEY and MySQL credentials.

Run the pipeline: python main.py.
