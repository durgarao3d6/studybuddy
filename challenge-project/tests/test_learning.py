import unittest
from unittest.mock import patch
from langchain_core.messages import AIMessage
from pydantic import ValidationError
from studybuddy.schemas import FlashcardSet, Quiz, QuizQuestion
from studybuddy.chat import chat
from quiz import run_quiz


class Recorder:
    def invoke(self, messages):
        self.sent = messages
        return AIMessage(content="What would you check?")


class LearningTests(unittest.TestCase):
    def test_memory(self):
        for keep, expected in [(None, True), (4, False)]:
            history = []
            fake = Recorder()
            for turn in ("I am Sam. Exam Friday", "loops", "lists", "What date?"):
                _, history = chat(history, turn, model=fake, keep=keep)
            self.assertEqual("Friday" in str(fake.sent), expected)
            self.assertEqual(sum(m.type == "system" for m in history), 1)
            self.assertEqual(len(history), 5 if keep else 9)

    def test_schema(self):
        bad = [(["a", "b", "c", "d"], i) for i in (-1, 4, True)]
        for options, answer in bad + [(["a"]*4, 0), (["a","b"], 0)]:
            with self.assertRaises(ValidationError):
                QuizQuestion(question="q", options=options, correct_index=answer)
        with self.assertRaises(ValidationError):
            FlashcardSet(topic="Python", cards=[])

    def test_scoring(self):
        q = QuizQuestion(question="2+2?", options=["1","2","3","4"], correct_index=3)
        with patch("builtins.input", side_effect=["0","4","4","1"]), patch("builtins.print"):
            self.assertEqual(run_quiz(Quiz(questions=[q]*3)), 2)
