"""Shared helpers for the manual grader smoke-test scripts in this folder.

These are not pytest assertions - they're small scripts you run directly
(e.g. `uv run python tests/test_graders.py`) to eyeball how a subject's
grading graph scores a handful of sample answers.
"""


def _print_single_stage_result(idx: int, sample: dict, result: dict) -> None:
    print(f"\n=== Question {idx} ===")
    print(f"Q: {sample['question']}")
    print(f"A: {sample['student_answer']}")
    print(f"\nScore: {result.get('score')}")
    print(f"Feedback: {result.get('feedback')}")
    print(f"Method: {result.get('method', 'LangGraph')}")
    print(f"Semantic Similarity: {result.get('semantic_similarity')}")
    print(f"Relevance: {result.get('relevance')}")
    print(f"Coherence: {result.get('coherence')}")
    print(f"Perplexity: {result.get('perplexity')}")
    print(f"Retry Count: {result.get('retry_count', 0)}")
    print("----------------------------")


def run_single_stage(graph, samples: list, label: str = "") -> None:
    """Invoke a subject's grading graph for each sample and print the result."""
    if label:
        print(f"\n########## {label} ##########")

    for idx, sample in enumerate(samples, 1):
        input_data = {
            "question": sample["question"],
            "student_answer": sample["student_answer"],
            "model_answer": sample.get("model_answer", ""),
            "question_marks": sample.get("question_marks"),
            "retry_count": 0,
            "score": None,
            "feedback": None,
        }
        result = graph.invoke(input_data)
        _print_single_stage_result(idx, sample, result)


def run_two_stage(module_name: str, graph, samples: list) -> None:
    """Run each sample through the first-pass grader, then the Gemma judge (LLM6).

    Used to smoke-test the full two-LLM grading pipeline for one module.
    """
    from grader.model_evaluator.rag_pipeline import evaluate_llm_output

    for idx, sample in enumerate(samples, 1):
        print(f"=== Module: {module_name} | Question {idx} ===")

        first_result = graph.invoke(sample)
        print("First LLM Grading Result:")
        print(f"Score: {first_result['score']}")
        print(f"Feedback: {first_result['feedback']}")
        print(f"Semantic Similarity: {first_result.get('semantic_similarity')}")
        print(f"Relevance: {first_result.get('relevance')}")
        print(f"Coherence: {first_result.get('coherence')}")
        print(f"Perplexity: {first_result.get('perplexity')}")
        print("----------------------------")

        second_result = evaluate_llm_output(
            module_name=module_name,
            question=sample["question"],
            student_answer=sample["student_answer"],
            model_answer=sample["model_answer"],
            llm_result=first_result,
            question_marks=sample["question_marks"],
        )
        print("Second LLM Evaluation (Gemma) Result:")
        print(f"Score: {second_result['score']}")
        print(f"Feedback: {second_result['feedback']}")
        print(f"Needs Review: {second_result['needs_review']}")
        print(f"Semantic Similarity: {second_result.get('semantic_similarity')}")
        print(f"Relevance: {second_result.get('relevance')}")
        print(f"Coherence: {second_result.get('coherence')}")
        print(f"Perplexity: {second_result.get('perplexity')}")
        print("============================\n")
