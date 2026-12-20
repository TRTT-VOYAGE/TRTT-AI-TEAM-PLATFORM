import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(path):
    with (ROOT / path).open(encoding="utf-8") as handle:
        return json.load(handle)


class TeamMappingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.topics = load("registry/topics.json")["topics"]
        cls.teams = load("registry/teams.json")["teams"]
        cls.mapping = load("registry/topic-team-map.json")["assignments"]
        cls.agents = load("registry/agents.json")["agents"]

    def test_exactly_six_unique_teams(self):
        self.assertEqual(len(self.teams), 6)
        ids = [team["id"] for team in self.teams]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_topic_has_exactly_one_primary_team(self):
        topic_ids = {topic["id"] for topic in self.topics}
        mapped_ids = [entry["topic_id"] for entry in self.mapping]
        self.assertEqual(len(mapped_ids), 20)
        self.assertEqual(set(mapped_ids), topic_ids)
        self.assertEqual(len(mapped_ids), len(set(mapped_ids)))

    def test_all_team_and_agent_references_resolve(self):
        team_ids = {team["id"] for team in self.teams}
        agent_ids = {agent["id"] for agent in self.agents}
        for entry in self.mapping:
            self.assertIn(entry["primary_team"], team_ids)
            self.assertTrue(set(entry["supporting_teams"]).issubset(team_ids))
            self.assertNotIn(entry["primary_team"], entry["supporting_teams"])
        for team in self.teams:
            self.assertIn(team["lead_agent_id"], agent_ids)
            self.assertTrue(set(team["supporting_agent_ids"]).issubset(agent_ids))
            self.assertTrue(set(team["topic_ids"]).issubset(topic_ids))

    def test_all_agents_remain_proposed_and_least_privilege(self):
        for agent in self.agents:
            self.assertEqual(agent["status"], "proposed")
            self.assertLessEqual(set(agent["permissions"]), {"read", "propose"})

    def test_primary_team_owns_declared_topic(self):
        team_by_id = {team["id"]: team for team in self.teams}
        for entry in self.mapping:
            self.assertIn(entry["topic_id"], team_by_id[entry["primary_team"]]["topic_ids"])


if __name__ == "__main__":
    unittest.main()
