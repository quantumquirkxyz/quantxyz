# QuantXYZ Audit Diagrams

These diagrams are source-grounded views of the current repository. They are
not a claim that the proposed target controls already exist.

## Current architecture

```mermaid
flowchart TD
    data["data_engineering"] --> contracts["data contracts"]
    contracts --> research["portfolio research"]
    research --> risk["risk metrics"]
    research --> evidence["ResearchEvidence"]
    backtest["backtesting engine"] --> position["PositionState"]
    position --> kill["kill switch"]
    governance["governance registries"] --> validators["validation scripts"]
    workflows["locked CI workflows"] --> validators
    validators --> evidence
```

## Research and reproducibility lifecycle

```mermaid
flowchart LR
    source["point-in-time source"] --> normalize["normalize timestamps"]
    normalize --> snapshot["observable snapshot"]
    snapshot --> experiment["research experiment"]
    experiment --> artifact["hashed evidence artifact"]
    artifact --> gate["governance gate"]
    gate --> review["human review"]
```

## Governance and promotion workflow

```mermaid
flowchart TD
    code["code and tests"] --> evidence["research evidence"]
    evidence --> provenance["provenance and reproduction"]
    provenance --> decision["decision log"]
    decision --> promotion["promotion decision"]
    promotion -->|"gates incomplete"| researchOnly["research only"]
    promotion -->|"all gates pass"| approved["approved scope"]
```

## Proposed correction seam

```mermaid
flowchart LR
    events["market events"] --> validate["validate sequence uniqueness"]
    validate --> engine["event backtest engine"]
    engine --> fills["unique fill identities"]
    scenarios["stress scenarios"] --> loss["non-negative loss transform"]
    loss --> report["risk report"]
```

The proposed correction adds two narrow checks at existing seams. It does not
introduce a new framework or change the research-only execution model.
