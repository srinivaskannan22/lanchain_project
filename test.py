from Textloader import retriever,retriever_chain
from ragas import evaluate
from ragas.metrics import (faithfulness,answer_relevancy,context_recall,context_precision)

question=["What are Python's key features","What is the difference between list and tuple in Python?","How does Python handle memory management?","What are Python's built-in data types?","What is the difference between is and == in Python?"]
ground_truth=["Python is interpreted, dynamically typed, object-oriented, and has a simple syntax. It supports high-level data structures and extensive libraries"," A list is mutable (can be changed), while a tuple is immutable (cannot be changed after creation)","Python uses automatic memory management with garbage collection (GC) and reference counting to free unused objects","Python has int, float, complex, str, list, tuple, set, dict, bool, and NoneType","is checks if two objects reference the same memory location, while == checks if their values are equal"]
answer=[]
context=[]
for query in question:
    answer.append(retriever_chain.invoke(query))
    context.append([docs.page_content for docs in retriever.get_relevant_documents(query)])

