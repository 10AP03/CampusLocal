import json, unittest
from unittest.mock import patch
from rag import Index, answer, ABSTAIN
from evaluate import QUESTIONS, score, summary
class TestRAG(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.idx=Index()
    def test_document(self):
        self.assertEqual(self.idx.pages,214)
        self.assertGreater(len(self.idx.chunks),200)
    def test_questions(self):
        self.assertEqual(len(QUESTIONS),25)
        self.assertEqual([sum(q["type"]==x for q in QUESTIONS) for x in ["easy","hard","unanswerable"]],[10,10,5])
    def test_retrieval(self):
        for method in ["overlap","bm25"]:
            hits=self.idx.search("How many total credits are proposed for the four-year CSE degree?",method)
            self.assertTrue({7,15}&{x["page"] for x in hits})
    @patch("rag.request")
    def test_valid_citation(self,mock):
        mock.return_value={"message":{"content":json.dumps({"answer":"163 credits","pages":[15]})}}
        a=answer(self.idx,"How many total credits are proposed for the four-year CSE degree?")
        self.assertEqual(a["pages"],[15])
        self.assertEqual(a["answer"],"163 credits")
        self.assertTrue(a["sources"])
        self.assertEqual(score(QUESTIONS[0],a),1)
    @patch("rag.request")
    def test_invalid_citation(self,mock):
        mock.return_value={"message":{"content":json.dumps({"answer":"Fake answer","pages":[999]})}}
        a=answer(self.idx,"How many total credits are proposed for CSE?")
        self.assertEqual(a["answer"],ABSTAIN)
        self.assertEqual(a["status"],"invalid_citation")
    @patch("rag.request")
    def test_abstention(self,mock):
        mock.return_value={"message":{"content":json.dumps({"answer":ABSTAIN,"pages":[]})}}
        a=answer(self.idx,"What is the annual tuition fee in rupees?")
        self.assertEqual(a["answer"],ABSTAIN)
        self.assertEqual(a["pages"],[])
    def test_no_matches(self):
        a=answer(self.idx,"zzzzqxvqqq")
        self.assertEqual(a["status"],"no_matches")
if __name__=="__main__":unittest.main()
