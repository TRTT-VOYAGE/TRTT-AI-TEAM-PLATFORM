import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class TopicCatalogueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "registry/topics.json").open(encoding="utf-8") as handle:
            cls.data = json.load(handle)
        cls.topics = cls.data["topics"]

    def test_exactly_twenty_numbered_topics(self):
        self.assertEqual(len(self.topics), 20)
        self.assertEqual(sorted(topic["number"] for topic in self.topics), list(range(1, 21)))

    def test_topic_ids_and_numbers_are_unique(self):
        ids = [topic["id"] for topic in self.topics]
        numbers = [topic["number"] for topic in self.topics]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(numbers), len(set(numbers)))

    def test_dependencies_reference_existing_topics(self):
        ids = {topic["id"] for topic in self.topics}
        for topic in self.topics:
            self.assertTrue(set(topic["depends_on"]).issubset(ids))
            self.assertNotIn(topic["id"], topic["depends_on"])

    def test_every_topic_has_subtopics_and_planning_status(self):
        for topic in self.topics:
            self.assertTrue(topic["subtopics"])
            self.assertEqual(topic["status"], "planned")
            self.assertIn(topic["phase"], range(1, 6))


if __name__ == "__main__":
    unittest.main()
