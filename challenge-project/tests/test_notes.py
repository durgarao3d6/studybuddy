import unittest
from pathlib import Path
from unittest.mock import patch

from langchain_core.runnables import RunnableLambda
from streamlit.testing.v1 import AppTest
from studybuddy.chains import summarise
from studybuddy.loaders import load_all, load_web
from studybuddy.schemas import FlashcardSet


class NotesTests(unittest.TestCase):
    def test_load_and_reduce(self):
        docs = load_all("data")
        pdf = [d for d in docs if "page" in d.metadata]
        self.assertEqual([1, 2], [d.metadata["page"] for d in pdf])
        self.assertEqual(3, len(docs))
        self.assertIn("factorial", load_web("data/recursion.html")[0].page_content)
        calls = []

        def reply(prompt):
            calls.append(prompt.to_messages()[-1].content)
            return "result" + str(len(calls))

        fake = RunnableLambda(reply)
        self.assertEqual(summarise(pdf, model=fake), "result1")
        self.assertEqual(summarise(pdf, "map-reduce", model=fake), "result4")
        self.assertEqual(calls[-1], "result2\n\nresult3")
        with self.assertRaises(ValueError):
            summarise([], model=fake)

    def test_app(self):
        ui = AppTest.from_file(str(Path("app.py").resolve()), default_timeout=30).run()
        self.assertFalse(ui.exception)
        with patch("studybuddy.chains.summarise", return_value="Sample summary"):
            ui.button[2].click().run()
            self.assertEqual(ui.markdown[-1].value, "Sample summary")
        cards = FlashcardSet(topic="x", cards=[dict(question=f"Q{i}", answer="A") for i in range(5)])
        with patch("studybuddy.chains.make_flashcards", return_value=cards):
            ui.button[1].click().run()
            self.assertEqual(len(ui.expander), 5)
        with patch("studybuddy.llm.get_llm", return_value=RunnableLambda(lambda _: "- a\n- b\n- c")):
            ui.button[0].click().run()
            self.assertEqual(ui.markdown[-1].value, "- a\n- b\n- c")
        ui.button[3].click().run()
        with patch("studybuddy.chat.get_llm") as client:
            from langchain_core.messages import AIMessage
            client.return_value.invoke.return_value = AIMessage(content="Study Python")
            ui.chat_input[0].set_value("Hello").run()
            self.assertEqual(len(ui.chat_message), 2)
            ui.button[4].click().run()
            self.assertEqual(len(ui.chat_message), 0)
