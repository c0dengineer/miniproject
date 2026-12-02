"""
interfaces.py
=============
Single source of truth for the fixed hand-off structures agreed by the team
(see "Standard Handoff Interfaces & Integration Contract" in the project doc).

Every member's real implementation, and every stub in stubs/, must return
data shaped exactly like these TypedDicts. Do NOT change field names or
types here without telling the whole team -- everything downstream (Member D's
orchestrator, evaluation, generation) is written against this contract.
"""

from typing import Dict, TypedDict, List, Optional


class OCRRecord(TypedDict):
    """Member A -> Member C"""
    sentence: str
    doc_type: str
    position: int


class BaselineOutput(TypedDict):
    """Member A -> Member D"""
    source_sentence: str
    baseline_translation: str
    position: int


class CleanSegment(TypedDict):
    """Member C -> Member B (same shape as OCRRecord)"""
    sentence: str
    doc_type: str
    position: int


class RetrievalOutput(TypedDict):
    """Member B -> Member C"""
    context: str
    similarity_score: float
    source: str


class RAGDecision(TypedDict):
    """Decision returned by Member C's decide_rag_or_fallback()."""
    use_rag: bool
    reason: str


class RAGHandoff(TypedDict):
    """Combined Member C -> Member D handoff assembled from C's two functions."""
    use_rag: bool
    rag_prompt: str
    reason: str


class EvaluationScores(TypedDict, total=False):
    # None means the metric could not run (for example, a missing package or
    # reference). It must not be reported as a genuine zero score.
    sacrebleu: Optional[float]
    comet: Optional[float]
    bertscore_f1: Optional[float]


EvaluationResult = Dict[str, EvaluationScores]


class TranslationResult(TypedDict):
    """Member D -> Final output"""
    baseline_translation: str
    rag_translation: str
    evaluation: EvaluationResult


class GenerationComparison(TypedDict):
    """Member D-only comparison record; not a cross-member handoff."""
    source_sentence: str
    baseline_translation: str
    nmt_refined_translation: str
    rag_translation: str
    evaluation: EvaluationResult


List  # re-exported for convenience in type hints elsewhere
