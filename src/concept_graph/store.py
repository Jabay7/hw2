"""
Loads and provides access to concept graph data from JSONL files.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

VALID_ID = re.compile(r'^[a-zA-Z0-9_-]+$')

RELATIONSHIP_TYPES = {"related", "broader", "narrower", "type", "instance"}

# Emojis shown next to each relationship type in the UI
REL_ICONS = {
    "related":   "↔",
    "broader":   "↑",
    "narrower":  "↓",
    "type":      "∈",
    "instance":  "→",
}


@dataclass
class Concept:
    id: str
    label: str
    description: str

    def __post_init__(self):
        if not VALID_ID.match(self.id):
            raise ValueError(f"Invalid concept id: {self.id!r}")


@dataclass
class Relationship:
    from_id: str
    type: str
    to_id: str

    def __post_init__(self):
        if self.type not in RELATIONSHIP_TYPES:
            raise ValueError(f"Unknown relationship type: {self.type!r}")


@dataclass
class ConceptGraph:
    concepts: dict[str, Concept] = field(default_factory=dict)
    # outgoing edges:  from_id -> list[Relationship]
    edges_out: dict[str, list[Relationship]] = field(default_factory=dict)
    # incoming edges:  to_id -> list[Relationship]
    edges_in: dict[str, list[Relationship]] = field(default_factory=dict)

    @classmethod
    def load(cls, data_dir: Path) -> "ConceptGraph":
        graph = cls()

        concepts_file = data_dir / "concepts.jsonl"
        for line in concepts_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            c = Concept(id=obj["id"], label=obj["label"], description=obj["description"])
            graph.concepts[c.id] = c

        rels_file = data_dir / "relationships.jsonl"
        for line in rels_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            r = Relationship(from_id=obj["from"], type=obj["type"], to_id=obj["to"])
            graph.edges_out.setdefault(r.from_id, []).append(r)
            graph.edges_in.setdefault(r.to_id, []).append(r)

        return graph

    def sorted_concepts(self) -> list[Concept]:
        return sorted(self.concepts.values(), key=lambda c: c.id)

    def outgoing(self, concept_id: str) -> list[Relationship]:
        return sorted(
            self.edges_out.get(concept_id, []),
            key=lambda r: (r.type, r.to_id),
        )

    def incoming(self, concept_id: str) -> list[Relationship]:
        return sorted(
            self.edges_in.get(concept_id, []),
            key=lambda r: (r.type, r.from_id),
        )

    def get_markdown(self, concept_id: str, concepts_dir: Path) -> str:
        md_path = concepts_dir / f"{concept_id}.md"
        if md_path.exists():
            return md_path.read_text(encoding="utf-8")
        c = self.concepts.get(concept_id)
        if c:
            return f"# {c.label}\n\n{c.description}\n"
        return f"# {concept_id}\n\n*(no content)*\n"
