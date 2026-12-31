from scripts.validate_curriculum_index import validate


def test_canonical_curriculum_graph_and_indexes_are_consistent() -> None:
    assert validate() == []
