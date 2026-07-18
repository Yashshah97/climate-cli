import unittest
from climate_cli import repositories

class TestRepositories(unittest.TestCase):

    def test_ClimateRepository(self):
        with self.assertRaises(TypeError):
            ClimateRepository()

    def test_InMemoryClimateRepository_load(self):
        repo = repositories.InMemoryClimateRepository()
        data = [(1.0, 2.0), (3.0, 4.0)]
        repo.store(data)
        self.assertEqual(repo.load("filename"), data)

    def test_FileClimateRepository_init(self):
        with self.assertRaises(TypeError):
            FileClimateRepository()

    def test_MemoryFileClimateRepository_init(self):
        repo = repositories.MemoryFileClimateRepository()
        self.assertEqual(repo.filename, "memory_file")

if __name__ == "__main__":
    unittest.main()
