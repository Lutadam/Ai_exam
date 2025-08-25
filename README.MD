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
    Using python 3.13.5
    Create a venv
    python -m venv venv
    venv\Scripts\activate     # Windows
    pip install -r requirements.txt 
run:
    backend with uvicorn main:app --reload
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
    
