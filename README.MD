donwload ollama:
https://ollama.com/download/windows
pull model:
https://ollama.com/search
pull the model that is required;
gemma2:9b,  
 llama3:8b,  
 mistral:7b,  
 deepseek-coder:6.7b,  
 codellama:13b  
start ollama:
ollama serve
ExamSytem(Backend)
setup:
Uses Python 3.13 and uv (https://docs.astral.sh/uv/) for env + dependency management
cd ExamSystem
uv sync # creates .venv and installs everything from pyproject.toml/uv.lock
copy .env.example to .env and fill in DB_PASSWORD, JWT_SECRET, etc.
run:
uv run uvicorn main:app --reload
after importing the SQL dump (first time only):
uv run python migrate_hash_passwords.py # hashes any plaintext passwords from the dump
exam-management-platform:
install nodejs(LTS)
check which node version is install node -v
check npm is working npm -v
if you get a policy issues do this:
Set-ExecutionPolicy RemoteSigned
in the frontend do:
npm install --legacy-peer-deps
run:
npm run dev
MySQL:
A sql file is given import it in MySQL
Replace the data if need

Tips:
Run backend, frontend inependently in two different terminals

Changes have been made but not tested
