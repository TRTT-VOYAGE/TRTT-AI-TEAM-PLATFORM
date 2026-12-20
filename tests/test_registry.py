import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]

class RegistryTests(unittest.TestCase):
    def load(self, relative_path):
        with (ROOT / relative_path).open(encoding="utf-8") as handle:
            return json.load(handle)

    def test_agent_registry_has_unique_ids_and_proposed_status(self):
        data = self.load("registry/agents.json")
        agents = data["agents"]
        ids = [agent["id"] for agent in agents]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(agent["status"] == "proposed" for agent in agents))
        self.assertTrue(all("permissions" in agent for agent in agents))

    def test_repository_registry_has_unique_ids(self):
        data = self.load("registry/repositories.json")
        ids = [repo["id"] for repo in data["repositories"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_workflow_registry_declares_gates_and_side_effects(self):
        data = self.load("registry/workflows.json")
        for workflow in data["workflows"]:
            self.assertTrue(workflow["trigger"])
            self.assertTrue(workflow["approval_gates"])
            self.assertIn("side_effects", workflow)
            self.assertIn("failure_policy", workflow)

if __name__ == "__main__":
    unittest.main()
