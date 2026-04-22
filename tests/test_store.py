import json
import pytest
from pathlib import Path

from concept_graph.store import (
    Concept,
    ConceptGraph,
    Relationship,
    RELATIONSHIP_TYPES,
    REL_ICONS,
)


# ---------------------------------------------------------------------------
# Concept
# ---------------------------------------------------------------------------

class TestConcept:
    @pytest.mark.parametrize("id_", ["algorithm", "binary-search", "type_system", "A1"])
    def test_valid_id(self, id_):
        c = Concept(id=id_, label="X", description="desc")
        assert c.id == id_

    @pytest.mark.parametrize("bad_id", ["", "has space", "dot.separated", "slash/bad", "bang!"])
    def test_invalid_id_raises(self, bad_id):
        with pytest.raises(ValueError, match="Invalid concept id"):
            Concept(id=bad_id, label="X", description="desc")

    def test_fields_stored(self):
        c = Concept(id="foo", label="Foo", description="A foo.")
        assert c.label == "Foo"
        assert c.description == "A foo."


# ---------------------------------------------------------------------------
# Relationship
# ---------------------------------------------------------------------------

class TestRelationship:
    @pytest.mark.parametrize("rel_type", sorted(RELATIONSHIP_TYPES))
    def test_all_valid_types_accepted(self, rel_type):
        r = Relationship(from_id="a", type=rel_type, to_id="b")
        assert r.type == rel_type

    def test_invalid_type_raises(self):
        with pytest.raises(ValueError, match="Unknown relationship type"):
            Relationship(from_id="a", type="unknown", to_id="b")

    def test_empty_type_raises(self):
        with pytest.raises(ValueError, match="Unknown relationship type"):
            Relationship(from_id="a", type="", to_id="b")


# ---------------------------------------------------------------------------
# REL_ICONS
# ---------------------------------------------------------------------------

def test_rel_icons_covers_all_types():
    assert set(REL_ICONS.keys()) == RELATIONSHIP_TYPES


# ---------------------------------------------------------------------------
# ConceptGraph — empty and basic construction
# ---------------------------------------------------------------------------

class TestEmptyGraph:
    def test_empty_has_no_concepts(self):
        assert ConceptGraph().concepts == {}

    def test_empty_outgoing_returns_empty(self):
        assert ConceptGraph().outgoing("anything") == []

    def test_empty_incoming_returns_empty(self):
        assert ConceptGraph().incoming("anything") == []


# ---------------------------------------------------------------------------
# ConceptGraph.load
# ---------------------------------------------------------------------------

class TestLoad:
    def test_loads_correct_concept_count(self, graph):
        assert len(graph.concepts) == 3

    def test_loaded_concept_fields(self, graph):
        c = graph.concepts["algorithm"]
        assert c.label == "Algorithm"
        assert "step-by-step" in c.description

    def test_loads_correct_relationship_count(self, graph):
        all_rels = [r for rels in graph.edges_out.values() for r in rels]
        assert len(all_rels) == 2

    def test_builds_incoming_index(self, graph):
        assert len(graph.edges_in.get("algorithm", [])) == 2

    def test_skips_blank_lines(self, tmp_path):
        (tmp_path / "concepts.jsonl").write_text(
            '\n{"id":"a","label":"A","description":"d"}\n\n', encoding="utf-8"
        )
        (tmp_path / "relationships.jsonl").write_text("", encoding="utf-8")
        g = ConceptGraph.load(tmp_path)
        assert "a" in g.concepts

    def test_load_invalid_concept_id_raises(self, tmp_path):
        (tmp_path / "concepts.jsonl").write_text(
            json.dumps({"id": "bad id", "label": "Bad", "description": "d"}), encoding="utf-8"
        )
        (tmp_path / "relationships.jsonl").write_text("", encoding="utf-8")
        with pytest.raises(ValueError, match="Invalid concept id"):
            ConceptGraph.load(tmp_path)

    def test_load_invalid_relationship_type_raises(self, tmp_path):
        (tmp_path / "concepts.jsonl").write_text(
            json.dumps({"id": "a", "label": "A", "description": "d"}), encoding="utf-8"
        )
        (tmp_path / "relationships.jsonl").write_text(
            json.dumps({"from": "a", "type": "bogus", "to": "a"}), encoding="utf-8"
        )
        with pytest.raises(ValueError, match="Unknown relationship type"):
            ConceptGraph.load(tmp_path)


# ---------------------------------------------------------------------------
# sorted_concepts
# ---------------------------------------------------------------------------

class TestSortedConcepts:
    def test_returns_all_concepts(self, graph):
        assert len(graph.sorted_concepts()) == 3

    def test_sorted_by_id(self, graph):
        ids = [c.id for c in graph.sorted_concepts()]
        assert ids == sorted(ids)

    def test_sorted_single_concept(self, tmp_path):
        (tmp_path / "concepts.jsonl").write_text(
            json.dumps({"id": "only", "label": "Only", "description": "d"}), encoding="utf-8"
        )
        (tmp_path / "relationships.jsonl").write_text("", encoding="utf-8")
        g = ConceptGraph.load(tmp_path)
        assert [c.id for c in g.sorted_concepts()] == ["only"]


# ---------------------------------------------------------------------------
# outgoing / incoming
# ---------------------------------------------------------------------------

class TestEdgeQueries:
    def test_outgoing_correct_edge(self, graph):
        rels = graph.outgoing("sorting-algorithm")
        assert len(rels) == 1
        assert rels[0].to_id == "algorithm"
        assert rels[0].type == "narrower"

    def test_outgoing_no_edges(self, graph):
        assert graph.outgoing("algorithm") == []

    def test_outgoing_unknown_id(self, graph):
        assert graph.outgoing("nonexistent") == []

    def test_incoming_correct_edges(self, graph):
        rels = graph.incoming("algorithm")
        from_ids = {r.from_id for r in rels}
        assert from_ids == {"sorting-algorithm", "recursion"}

    def test_incoming_no_edges(self, graph):
        assert graph.incoming("sorting-algorithm") == []

    def test_incoming_unknown_id(self, graph):
        assert graph.incoming("nonexistent") == []

    def test_outgoing_sorted_by_type_then_to_id(self, data_dir):
        extra = [
            {"from": "algorithm", "type": "narrower", "to": "sorting-algorithm"},
            {"from": "algorithm", "type": "narrower", "to": "recursion"},
            {"from": "algorithm", "type": "related", "to": "recursion"},
        ]
        with (data_dir / "relationships.jsonl").open("a", encoding="utf-8") as f:
            for r in extra:
                f.write(json.dumps(r) + "\n")
        g = ConceptGraph.load(data_dir)
        rels = g.outgoing("algorithm")
        keys = [(r.type, r.to_id) for r in rels]
        assert keys == sorted(keys)

    def test_incoming_sorted_by_type_then_from_id(self, graph):
        rels = graph.incoming("algorithm")
        keys = [(r.type, r.from_id) for r in rels]
        assert keys == sorted(keys)


# ---------------------------------------------------------------------------
# get_markdown
# ---------------------------------------------------------------------------

class TestGetMarkdown:
    def test_returns_file_content_when_present(self, graph, tmp_path):
        md_dir = tmp_path / "concepts"
        md_dir.mkdir()
        (md_dir / "algorithm.md").write_text("# Custom\n\nFile content.\n", encoding="utf-8")
        assert "File content." in graph.get_markdown("algorithm", md_dir)

    def test_file_takes_precedence_over_description(self, graph, tmp_path):
        md_dir = tmp_path / "concepts"
        md_dir.mkdir()
        (md_dir / "algorithm.md").write_text("# Override\n", encoding="utf-8")
        content = graph.get_markdown("algorithm", md_dir)
        assert "step-by-step" not in content

    def test_fallback_includes_label_and_description(self, graph, tmp_path):
        md_dir = tmp_path / "concepts"
        md_dir.mkdir()
        content = graph.get_markdown("algorithm", md_dir)
        assert "Algorithm" in content
        assert "step-by-step" in content

    def test_unknown_concept_returns_placeholder(self, graph, tmp_path):
        md_dir = tmp_path / "concepts"
        md_dir.mkdir()
        content = graph.get_markdown("nonexistent", md_dir)
        assert "no content" in content


# ---------------------------------------------------------------------------
# Integration: real project data
# ---------------------------------------------------------------------------

class TestRealData:
    def test_concept_count(self, real_graph):
        assert len(real_graph.concepts) == 21

    def test_relationship_count(self, real_graph):
        all_rels = [r for rels in real_graph.edges_out.values() for r in rels]
        assert len(all_rels) == 56

    def test_all_relationship_targets_exist(self, real_graph):
        missing = [
            r.to_id
            for rels in real_graph.edges_out.values()
            for r in rels
            if r.to_id not in real_graph.concepts
        ]
        assert missing == [], f"Relationships point to unknown concepts: {missing}"

    def test_all_relationship_sources_exist(self, real_graph):
        missing = [
            r.from_id
            for rels in real_graph.edges_in.values()
            for r in rels
            if r.from_id not in real_graph.concepts
        ]
        assert missing == [], f"Relationships come from unknown concepts: {missing}"

    def test_sorted_concepts_are_alphabetical(self, real_graph):
        ids = [c.id for c in real_graph.sorted_concepts()]
        assert ids == sorted(ids)

    def test_every_concept_has_at_least_one_relationship(self, real_graph):
        isolated = [
            c.id
            for c in real_graph.concepts.values()
            if not real_graph.outgoing(c.id) and not real_graph.incoming(c.id)
        ]
        assert isolated == [], f"Isolated concepts (no relationships): {isolated}"
