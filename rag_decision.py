"""Member C's delivered threshold decision and RAG prompt contract.

This is the executable project copy of ``handoffs/rag_decision.py``. Keep its
function names and return fields aligned with the Member C -> D interface.
"""


def decide_rag_or_fallback(
    similarity_score,
    source,
    expected_doc_type,
    threshold=0.78,
):
    """Use retrieval only when score and document-type checks both pass."""
    if similarity_score is None:
        return {"use_rag": False, "reason": "No similarity score available."}
    if not source:
        return {"use_rag": False, "reason": "No retrieval source available."}
    if not expected_doc_type:
        return {
            "use_rag": False,
            "reason": "Expected document type is unavailable; cannot validate retrieval source.",
        }

    source_doc_type = source.split(":", 1)[0]
    if source_doc_type != expected_doc_type:
        return {
            "use_rag": False,
            "reason": (
                f"Retrieved document type '{source_doc_type}' does not match "
                f"expected document type '{expected_doc_type}'."
            ),
        }
    if similarity_score < threshold:
        return {
            "use_rag": False,
            "reason": (
                f"Similarity score {similarity_score:.4f} is below the "
                f"provisional threshold {threshold:.2f}."
            ),
        }
    return {
        "use_rag": True,
        "reason": (
            f"Similarity score {similarity_score:.4f} meets the provisional "
            "threshold and document type matches."
        ),
    }


def build_rag_prompt(sentence, context):
    """Build Member C's Marathi-to-English education-domain RAG prompt."""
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
