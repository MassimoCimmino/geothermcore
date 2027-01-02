# Geothermcore

```{include} ../README.md
:start-after: <!-- SPHINX-START -->
:end-before: <!-- SPHINX-END -->
```

## Scientific scope

Geothermcore aims to provide the foundations for representing geothermal energy
systems and evaluating their local thermal and hydraulic behaviour.

The planned scientific components are organized into four areas.

### Geometry

Geometrical representations of boreholes and borefields, coordinate
transformations, and spatial relationships between physical components.

### Fluid flow and heat transfer

Scientific correlations for fluid flow, pressure losses and convective heat
transfer, together with conductive and convective thermal resistances.

### Borehole heat exchangers

Physical representations of borehole heat exchangers, hydraulic configurations,
the direct multipole method, and local thermal resistance and conductance
networks.

### Hydraulic networks

Physical connections between borehole heat exchangers, flow distribution,
pressure losses, mass conservation and fluid mixing.

## Computational portability

Geothermcore is designed around the
[Python Array API standard](https://data-apis.org/array-api/latest/).

The same scientific formulations are intended to support individual physical
components, collections of components and batches of operating conditions or
design parameters.

Backend compatibility and supported computational capabilities will be
documented for each scientific component.

## Development

Geothermcore is an open-source scientific software project. Contributions
include scientific formulations, numerical verification, software development,
documentation and executable examples.

- {ref}`project-charter` — Scientific objectives and scope.
- {doc}`development/scientific-development` — From a physical model to a
  verified implementation.
- {doc}`development/governance` — Project leadership and decision-making.
- {doc}`development/contributing` — Development workflow and verification
  requirements.
- {doc}`development/ai-policy` — Responsible use of artificial intelligence.
- {doc}`development/code-of-conduct` — Community standards and participation.
- {doc}`development/security` — Private vulnerability reporting.

The source code and development activities are hosted on
[GitHub](https://github.com/MassimoCimmino/geothermcore).

## Citation

If you use Geothermcore in your research, please cite the software and identify
the version or Git commit used in your calculations.

Citation metadata is available in the project's
[CITATION.cff](https://github.com/MassimoCimmino/geothermcore/blob/main/CITATION.cff)
file.

Please also cite the original scientific publications describing the physical
models, correlations and numerical methods used in your work.

```{toctree}
:caption: Development
:maxdepth: 1
:hidden:

development/charter
development/scientific-development
development/governance
development/contributing
development/ai-policy
development/code-of-conduct
development/security
```

## Indices and tables

- {ref}`genindex`
- {ref}`search`
