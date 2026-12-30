# Python for quants

This series treats Python as an engineering language for mathematical
contracts. Each chapter links a syntax decision to a research failure mode.

| Chapter | You will build | Failure prevented |
|---|---|---|
| [01](01-python-data-model-and-typing.md) | typed immutable records | unit and interface confusion |
| [02](02-numpy-vectorization-and-numerical-stability.md) | stable vector calculations | overflow and cancellation |
| [03](03-code-architecture-in-quantxyz.md) | a module dependency map | circular imports and duplication |
| [04](04-debugging-profiling-and-testing.md) | invariant tests and profiling | false confidence and hidden hotspots |

~~~mermaid
flowchart LR
    Types[types and contracts] --> Arrays[vectorized numerics]
    Arrays --> Modules[composable modules]
    Modules --> Tests[tests and profiling]
    Tests --> Research[reproducible research]
~~~

## Setup

~~~bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev,notebooks]"
~~~
