from typing import List, TypedDict


class GraphState(TypedDict):
    """
    Represents the state of the graph.

    Attributes:
        question: The question that the user asked.
        generation: The generation that the model produced.
        web_search: Whether the model performed a web search.
        documents: The documents that the model used to answer the question.
    """

    question: str
    generation: str
    web_search: bool
    documents: List[str]
