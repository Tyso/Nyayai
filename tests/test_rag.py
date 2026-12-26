import unittest
from rag.chunking import chunk_pages
from rag.preprocessing import clean_text
from rag.citations import validate_citations
from rag.evidence import normalize_evidence

class RagTests(unittest.TestCase):
    def test_chunks(self):
        rows = list(chunk_pages([{'page': 1, 'text': 'a b c d e'}], 3, 1))
        self.assertEqual([r['text'] for r in rows], ['a b c', 'c d e'])
    def test_clean(self):
        self.assertEqual(clean_text('a\n b'), 'a b')
    def test_citations(self):
        report = {'claims': [{'text': 'x', 'sources': ['bad']}]}
        self.assertEqual(validate_citations(report, [{'id': 'S1'}])['claims'], [])
    def test_evidence(self):
        self.assertEqual(normalize_evidence({'evidence': [None]})['evidence'], [])
