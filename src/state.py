from typing import TypedDict, Literal

from src.schemas import (
    Sections, 
    AspectBasedSummary,
    CitationSentences,
    CitationContext,
    ReportScore,
)


class State(TypedDict):
    file_path: str
    full_text: str
    sections: Sections
    aspect_based_summary: AspectBasedSummary
    summary_evaluation: Literal["PASS", "FAIL"]
    comprehensive_summary: str
    citation_sentences: CitationSentences
    citation_contexts: list[CitationContext]
    research_proposal: str
    final_report: str
    report_score: ReportScore