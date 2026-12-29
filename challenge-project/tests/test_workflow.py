import unittest
from unittest.mock import patch
from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda
from studybuddy.chains import build_chains, validate_points
from studybuddy.llm import get_llm


class StudyTests(unittest.TestCase):
    def test_batch(self):
        calls = []

        def reply(prompt):
            system, human = prompt.to_messages()
            calls.append(human.content)
            if "Teach" in system.content:
                return AIMessage(content="Example: " + human.content.split("Explain ")[1])
            return AIMessage(content=f"- {human.content}\n- Application\n- Check")

        explain, revise, study = build_chains(RunnableLambda(reply))
        topics = ["recursion", "loops", "lists"]
        out = study.batch([dict(topic=t, level="college") for t in topics],
                          config={"max_concurrency": 1})
        self.assertEqual(len(calls), 6)
        self.assertEqual(len(out), 3)
        for topic, result in zip(topics, out):
            self.assertIn("Example: " + topic, result)
        revise.invoke({"text": "saved"})
        self.assertEqual(calls[-1], "saved")
        self.assertEqual(len(calls), 7)

    def test_bad_output(self):
        with self.assertRaises(ValueError):
            validate_points("- Just one")

    @patch("studybuddy.llm.load_dotenv")
    def test_settings(self, _):
        for provider in ("groq", "unknown"):
            with patch.dict("os.environ", {"LLM_PROVIDER": provider}, clear=True):
                with self.assertRaises(ValueError):
                    get_llm()

    @patch("studybuddy.llm.load_dotenv")
    def test_client_selection(self, _):
        for name, client in [("groq", "ChatGroq"), ("ollama", "ChatOllama")]:
            with patch.dict("os.environ", {"LLM_PROVIDER": name, "GROQ_API_KEY": "fake"}, clear=True):
                self.assertEqual(type(get_llm()).__name__, client)
