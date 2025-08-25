from grader.model_router import route_model
from grader.model_evaluator.rag_pipeline import evaluate_llm_output

# Pick the module to test
# module_name = "OOP Java Module"
# graph = route_model(module_name)

# # Sample input data
# input_data = [
#     {
#         "question": "What is inheritance in Java?",
#         "student_answer": "Inheritance is when a class acquires the properties and behaviors of another class.",
#         "model_answer": "Inheritance in Java is a mechanism where one class inherits the fields and methods of another class using the 'extends' keyword, promoting code reuse.",
#         "question_marks": 5
#     },
#     {
#         "question": "Explain polymorphism in Java.",
#         "student_answer": "Polymorphism allows methods to do different things based on the object it is acting upon.",
#         "model_answer": "Polymorphism in Java allows methods to be defined in such a way that they can operate on objects of different classes, typically through method overriding or method overloading.",
#         "question_marks": 8
#     }
# ]
# module_name = "C Programming Module"
# graph = route_model(module_name)

# # Sample input data
# input_data = [
#     {
#         "question": "Explain the difference between a pointer and an array in C.",
#         "student_answer": "A pointer stores the address of a variable, while an array stores a sequence of elements. Arrays are fixed in size.",
#         "model_answer": "In C, an array is a collection of elements stored in contiguous memory locations, and its name often acts as a constant pointer to its first element. A pointer is a variable that stores a memory address, and it can point to different variables or arrays during execution.",
#         "question_marks": 6
#     },
#     {
#         "question": "What is the difference between call by value and call by reference in C?",
#         "student_answer": "Call by value sends the actual value to the function, while call by reference sends the address.",
#         "model_answer": "In C, call by value means passing a copy of the variable to the function, so changes inside the function do not affect the original variable. Call by reference means passing the address of the variable (usually via pointers), allowing the function to modify the original variable directly.",
#         "question_marks": 7
#     }
# ]

# module_name = "Python Programming"
# graph = route_model(module_name)

# # Sample input data
# input_data = [
#     {
#         "question": "What is the difference between a list and a tuple in Python?",
#         "student_answer": "A list is mutable but a tuple is immutable.",
#         "model_answer": "In Python, a list is an ordered collection that is mutable, meaning its elements can be modified after creation. A tuple is an ordered collection that is immutable, so its elements cannot be changed once created.",
#         "question_marks": 6
#     },
#     {
#         "question": "Explain the concept of list comprehension in Python.",
#         "student_answer": "It is a way to make lists using a loop in a single line.",
#         "model_answer": "List comprehension in Python provides a concise way to create lists using a single line syntax. It combines iteration and optional conditionals to produce a new list from an iterable, e.g., `[x**2 for x in range(5) if x % 2 == 0]`.",
#         "question_marks": 7
#     }
# ]
# module_name = "Risk management"
# graph = route_model(module_name)

# # Sample input data
# input_data = [
#     {
#         "question": "What is risk assessment in risk management?",
#         "student_answer": "It is the process of finding risks.",
#         "model_answer": "Risk assessment is the systematic process of identifying, analyzing, and evaluating potential risks that could negatively impact an organization’s objectives, allowing for informed decision-making on mitigation strategies.",
#         "question_marks": 5
#     },
#     {
#         "question": "Explain the difference between qualitative and quantitative risk analysis.",
#         "student_answer": "Qualitative is subjective and quantitative is numbers.",
#         "model_answer": "Qualitative risk analysis assesses risks based on descriptive scales (e.g., high/medium/low) using expert judgment and experience. Quantitative risk analysis assigns numerical values to risks, often using statistical models and probability calculations to estimate potential impacts.",
#         "question_marks": 8
#     }
# ]

module_name = "Database Module"
graph = route_model(module_name)

input_data = [
    {
        "question": "What is 1NF?",
        "student_answer": " first normalisation form",
        "model_answer": "1NF is the first normal form in database normalization, which requires that all entries in a column are atomic and that each column contains only one value.",
        "question_marks": 8
    },
    {
        "question": "Explain the difference between primary key and foreign key.",
        "student_answer": "A primary key uniquely identifies a record, while a foreign key links to a primary key in another table.",
        "model_answer": "A primary key is a unique identifier for each record in a table, ensuring no two rows have the same value. A foreign key is a field (or collection of fields) in one table that uniquely identifies a row of another table, establishing a relationship between the two tables.",
        "question_marks": 6
    }
]


def run_two_llm_pipeline(module_name, input_data):
    for idx, single_input in enumerate(input_data, 1):
        print(f"=== Module: {module_name} | Question {idx} ===")

        # First LLM grading
        first_llm_result = graph.invoke(single_input)
        print("First LLM Grading Result:")
        print(f"Score: {first_llm_result['score']}")
        print(f"Feedback: {first_llm_result['feedback']}")
        print(f"Semantic Similarity: {first_llm_result.get('semantic_similarity')}")
        print(f"Relevance: {first_llm_result.get('relevance')}")
        print(f"Coherence: {first_llm_result.get('coherence')}")
        print(f"Perplexity: {first_llm_result.get('perplexity')}")
        print("----------------------------")

        # Second LLM evaluation (Gemma / LLM6)
        second_llm_result = evaluate_llm_output(
            module_name=module_name,
            question=single_input['question'],
            student_answer=single_input['student_answer'],
            model_answer=single_input['model_answer'],
            llm_result=first_llm_result,  # pass the first LLM grading
            question_marks=single_input['question_marks']  # pass question marks
        )
        print("Second LLM Evaluation (Gemma) Result:")
        print(f"Score: {second_llm_result['score']}")
        print(f"Feedback: {second_llm_result['feedback']}")
        print(f"Needs Review: {second_llm_result['needs_review']}")
        print(f"Semantic Similarity: {second_llm_result.get('semantic_similarity')}")
        print(f"Relevance: {second_llm_result.get('relevance')}")
        print(f"Coherence: {second_llm_result.get('coherence')}")
        print(f"Perplexity: {second_llm_result.get('perplexity')}")
        print("============================\n")

if __name__ == "__main__":
    run_two_llm_pipeline(module_name, input_data)
