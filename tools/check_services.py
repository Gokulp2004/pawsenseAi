"""
Diagnostic: initialize search engine, model manager, and RAG service.
Run with the project's virtualenv python to reproduce startup errors.
"""
import traceback
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from search.semantic_search import SemanticSearchEngine
from models.model_manager import ModelManager
from services.rag_service import RAGService


def main():
    try:
        print('Initializing SemanticSearchEngine...')
        search_engine = SemanticSearchEngine()
        data_sources = {
            'pet_care': os.path.join('data', 'pet_care_qa.json'),
            'cattle_care': os.path.join('data', 'cattle_care_qa.json'),
        }
        idx_results = search_engine.initialize_all(data_sources)
        print('Index results:', idx_results)

        print('Loading ModelManager...')
        mm = ModelManager()
        ok = mm.load()
        print('Model loaded:', ok, 'info:', mm.get_model_info())

        print('Initializing RAGService...')
        rag = RAGService(search_engine, mm)
        sample = rag.answer('pet_care', 'What are signs of heatstroke in dogs?', top_k=1)
        print('Sample answer length:', len(sample.get('answer', '')))
    except Exception as e:
        print('EXCEPTION during diagnostics:')
        traceback.print_exc()


if __name__ == '__main__':
    main()
