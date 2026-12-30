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

The {ref}`project-charter` describes the project's mission, scientific scope,
architectural principles and development objectives.

The {doc}`development/governance` page explains how maintainers make decisions,
review scientific contributions and authorize releases.

Geothermcore welcomes responsible use of artificial intelligence in scientific
software development. The {doc}`development/ai-policy` establishes expectations
for contributor responsibility, scientific verification and disclosure.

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
development/governance
development/ai-policy
```

## Indices and tables

- {ref}`genindex`
- {ref}`modindex`
- {ref}`search`
