"""
RAG Service — Retrieval-Augmented Generation pipeline.
Retrieves relevant context via semantic search and generates
answers using FLAN-T5 with few-shot prompting.
"""
from search.semantic_search import SemanticSearchEngine
from models.model_manager import ModelManager


class RAGService:
    """Combines semantic search retrieval with FLAN-T5 generation."""

    def __init__(self, search_engine: SemanticSearchEngine, model_manager: ModelManager):
        self.search_engine = search_engine
        self.model_manager = model_manager

    def build_prompt(self, category: str, question: str, top_k: int = 3) -> tuple:
        """Retrieve context and build a few-shot prompt.

        Returns:
            (prompt: str, retrieved_context: list[dict])
        """
        # Retrieve relevant Q&A pairs
        results = self.search_engine.search(category, question, top_k=top_k)

        # Build the expert role
        if category == "pet_care":
            role = "You are an expert veterinarian specializing in pet care."
        elif category == "cattle_care":
            role = "You are an expert veterinarian specializing in cattle and livestock care."
        else:
            role = "You are an expert in animal care."

        # Construct few-shot prompt with retrieved context
        prompt = f"{role}\n\n"
        prompt += "Use the following reference information to answer the question accurately and thoroughly.\n\n"

        for i, result in enumerate(results, 1):
            data = result.get("data", {})
            q = data.get("input", "").strip()
            a = data.get("output", "").strip()
            if q and a:
                prompt += f"Reference {i}:\nQ: {q}\nA: {a}\n\n"

        prompt += f"Now answer the following question in detail:\nQ: {question}\nA:"

        return prompt, results

    def answer(self, category: str, question: str, top_k: int = 3) -> dict:
        """Full RAG pipeline: retrieve → augment → generate.

        Returns:
            {
                "answer": str,
                "context": list[dict],
                "prompt": str,
                "model_source": str,
            }
        """
        # Build the prompt with retrieved context
        prompt, context = self.build_prompt(category, question, top_k)

        # The base model is not reliable enough for this small veterinary dataset,
        # so only use generation when a finetuned checkpoint is actually available.
        if self.model_manager.model_source != "finetuned":
            answer = self._fallback_answer(context)
            return {
                "answer": answer,
                "context": context,
                "prompt": prompt,
                "model_source": "retrieval",
            }

        # If the model is unavailable, fall back to the best retrieved answer.
        if not self.model_manager.is_loaded():
            answer = self._fallback_answer(context)
            return {
                "answer": answer,
                "context": context,
                "prompt": prompt,
                "model_source": "retrieval",
            }

        # Generate the answer
        answer = self.model_manager.generate_answer(prompt)
        if answer.startswith("⚠️ Model not loaded") or answer.startswith("Error generating response"):
            answer = self._fallback_answer(context)

        return {
            "answer": answer,
            "context": context,
            "prompt": prompt,
            "model_source": self.model_manager.model_source or "unknown",
        }

    def _fallback_answer(self, context: list) -> str:
        """Use retrieved context as a deterministic fallback answer."""
        if not context:
            return "I could not find a matching reference in the knowledge base. Please rephrase your question or try another topic."

        best = context[0].get("data", {}) if isinstance(context[0], dict) else {}
        answer = best.get("output", "")
        if answer:
            return answer

        return "I found related context, but no answer text was available for this question."
