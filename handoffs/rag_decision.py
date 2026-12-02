def decide_rag_or_fallback(
    similarity_score,
    source,
    expected_doc_type,
    threshold=0.78
):
    """
    Decide whether retrieved context should be used for RAG.

    The threshold is provisional and will be recalibrated
    after the final OCR-cleaned retrieval results are available.
    """

    if similarity_score is None:
        return {
            "use_rag": False,
            "reason": "No similarity score available."
        }

    if not source:
        return {
            "use_rag": False,
            "reason": "No retrieval source available."
        }

    source_doc_type = source.split(":", 1)[0]

    if source_doc_type != expected_doc_type:
        return {
            "use_rag": False,
            "reason": (
                f"Retrieved document type '{source_doc_type}' "
                f"does not match expected document type "
                f"'{expected_doc_type}'."
            )
        }

    if similarity_score < threshold:
        return {
            "use_rag": False,
            "reason": (
                f"Similarity score {similarity_score:.4f} "
                f"is below the provisional threshold {threshold:.2f}."
            )
        }

    return {
        "use_rag": True,
        "reason": (
            f"Similarity score {similarity_score:.4f} "
            f"meets the provisional threshold and "
            f"document type matches."
        )
    }


def build_rag_prompt(sentence, context):
    """
    Build the prompt for RAG-based Marathi to English translation.
    """

    return f"""
You are a Marathi to English translator for official Education-domain documents.

Translate the Marathi sentence into clear and accurate English.

Use the retrieved context only when it is relevant to the sentence.
Use it to preserve official terminology, names, numbers, dates,
percentages, department names and policy terms accurately.

Do not add information that is not present in the Marathi sentence.
Do not copy unrelated information from the retrieved context.

Marathi sentence:
{sentence}

Retrieved context:
{context}

Return only the English translation.
""".strip()