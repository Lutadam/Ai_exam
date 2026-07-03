# backend/grader/model_router.py
from grader.engine import build_graph
from grader.subjects.c_programming import CONFIG as c_config
from grader.subjects.database import CONFIG as db_config
from grader.subjects.python_programming import CONFIG as python_config
from grader.subjects.risk_management import CONFIG as risk_config
from grader.subjects.oop_java import CONFIG as java_config

SUPPORTED_MODULES = {
    "C Programming Module": build_graph(c_config),
    "Database Module": build_graph(db_config),
    "Python Programming": build_graph(python_config),
    "Risk management": build_graph(risk_config),
    "OOP Java Module": build_graph(java_config),
}

def route_model(module_name: str):
    print("[DEBUG] Routing module:", module_name)
    print("[DEBUG] Available modules:", list(SUPPORTED_MODULES.keys()))

    if module_name not in SUPPORTED_MODULES:
        raise ValueError(f"Unsupported module: {module_name}. Supported modules: {list(SUPPORTED_MODULES.keys())}")
    
    return SUPPORTED_MODULES[module_name]