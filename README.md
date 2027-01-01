# Geothermcore

[![CI](https://github.com/MassimoCimmino/geothermcore/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/MassimoCimmino/geothermcore/actions/workflows/ci.yml)
[![Documentation](https://readthedocs.org/projects/geothermcore/badge/?version=latest)](https://geothermcore.readthedocs.io/)

<!-- SPHINX-START -->

Geothermcore is an open-source Python library for modelling geothermal energy
systems. Its initial focus is on borehole heat exchangers, borefields and their
hydraulic networks.

Geothermcore aims to give researchers and software developers a common set of
physical models and correlations they can use in their own calculations.
Applications choose how to discretize the system and solve the governing
equations.

**Development status.** The package can be installed from source. The scientific
features described below are planned. The current package contains no public
scientific API.

<!-- SPHINX-END -->

The [Geothermcore documentation](https://geothermcore.readthedocs.io/) describes
the scientific scope, development principles and contribution guidelines.

## Scientific scope

The initial scope follows the steps involved in modelling a borehole heat
exchanger and connecting it to a borefield.

| Component                   | Planned capabilities                                                                                      |
| --------------------------- | --------------------------------------------------------------------------------------------------------- |
| Boreholes and borefields    | Represent individual boreholes and collections, transform coordinates and evaluate distances.             |
| Pipe flow and heat transfer | Evaluate friction factors, pressure losses, convection coefficients and pipe wall thermal resistances.    |
| Borehole cross-sections     | Apply the direct multipole method and evaluate resistance, delta-resistance and conductance matrices.     |
| Borehole heat exchangers    | Combine geometry, materials and hydraulic connections to evaluate local thermal and hydraulic properties. |
| Hydraulic networks          | Describe series and parallel connections, flow distribution, pressure losses and mixing at junctions.     |

For example, an application could use Geothermcore to evaluate the local
borehole thermal resistance at several depths using the fluid temperature and
mass flow rate at each location. The application would determine the axial
temperature distribution and the effective thermal resistance of the complete
borehole.

Geothermcore will obtain temperature-dependent fluid properties from
[SecondaryCoolantProps](https://pypi.org/project/SecondaryCoolantProps/).

The [project charter](docs/development/charter.md) describes the scientific
objectives, scope boundaries and development principles in greater detail.

## Array API support

Geothermcore will use the
[Python Array API standard](https://data-apis.org/array-api/latest/) to support
calculations with different array libraries. The goal is to use the same
physical models for a single borehole, a borefield or a batch of design
alternatives.

Each scientific component will document its input shapes, broadcasting rules and
tested backends. Support for compilation, automatic differentiation and
execution on different devices will be verified separately.

## Development setup

With Python 3.12 or later and [uv](https://docs.astral.sh/uv/), run the
following commands from the root of a local checkout.

```console
uv sync --locked
uv run --locked pytest
```

The library supports Python 3.12 and later. The documentation dependencies
require Python 3.13 or later. To build the documentation locally with the
project's standard Python 3.14 environment, run

```console
uvx --python 3.14 nox --non-interactive -s docs
```

Open `docs/_build/html/index.html` in a browser to view the result.

## Contributing

We welcome scientific reference cases, reports of discrepancies, code,
documentation and examples. For a proposed scientific model, please include the
source of the formulation, its assumptions and an independent way to check the
results.

Geothermcore welcomes AI-assisted contributions. Contributors are responsible
for reviewing and verifying their work and disclosing substantive AI assistance.

Please consult the following documents before contributing.

- [Contribution guidelines](.github/CONTRIBUTING.md)
- [Project governance](GOVERNANCE.md)
- [AI contribution policy](AI_POLICY.md)
- [Code of conduct](CODE_OF_CONDUCT.md)

## Security

Please report suspected security vulnerabilities privately, following the
instructions in the [security policy](SECURITY.md).

## Citation

If you use Geothermcore in your research, please cite the software and identify
the version or Git commit used in your calculations.

Citation metadata is available in [CITATION.cff](CITATION.cff).

Please also cite the original scientific publications describing the physical
models, correlations and numerical methods used in your work.

## License

Geothermcore is distributed under the [BSD 3-Clause License](LICENSE).

Copyright © 2026 Massimo Cimmino.
