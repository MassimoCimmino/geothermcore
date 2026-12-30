(project-charter)=

# Project charter

## Project identity

Geothermcore is an open-source Python library for modelling geothermal energy
systems. Its initial focus is on borehole heat exchangers, borefields and their
hydraulic networks. The project uses the BSD 3-Clause License.

This charter defines the scientific scope and development principles of
Geothermcore. It describes the intended capabilities of the library. The
documentation for each release identifies the features available in that
version.

## Mission

Geothermcore aims to give researchers and developers a common, independently
verified set of physical models, scientific correlations and numerical methods.
Applications can use these components while retaining control over their
discretizations, solution algorithms and simulation procedures.

## Objectives

- **Scientific consistency.** Maintain common implementations of physical models
  and document their assumptions, conventions, validity ranges and limitations.
- **Reusability.** Make individual scientific functions accessible on their own
  and allow developers to combine them into more complex physical models.
- **Computational portability.** Use the Python Array API standard to support
  different numerical libraries and hardware architectures.
- **Numerical reliability.** Give scientific correctness, accuracy and numerical
  stability priority over portability and speed.
- **Verification and reproducibility.** Provide reproducible evidence for
  scientific results and share verification work across applications.
- **Maintainability.** Keep the code, documentation and tests accessible to
  contributors as scientific knowledge and computational tools evolve.

## Intended users

Geothermcore serves researchers developing or evaluating geothermal models,
developers of simulation and design software, engineers performing specialized
calculations, and educators and students studying geothermal energy systems. It
also supports research into numerical methods, optimization and sensitivity
analysis.

## Scientific scope

### Geometry

The library represents borehole dimensions, positions, orientations and
trajectories, both individually and in borefields. Geometrical operations
include evaluating axial positions, transforming coordinates, subdividing
geometries and computing relative positions, distances and orientations.

A borefield describes a collection of geometries. Its arrangement in an array
does not determine the hydraulic connections between boreholes or the numerical
discretization used by an application.

### Fluid flow and heat transfer

The scope includes flow velocities, characteristic dimensions, dimensionless
quantities, flow regimes, friction factors, distributed and local pressure
losses, and hydrostatic pressure contributions.

Local heat transfer models cover convection, conduction through pipe walls,
thermal interactions between pipes, and heat transfer between pipes and the
borehole wall. Where applicable, models accommodate spatial variations in
properties and operating conditions.

Individual correlations remain accessible independently of the policies used to
select or combine them across flow regimes.

### Multipole method

The initial development will consolidate existing direct multipole
implementations for borehole cross-sections. This work includes evaluating
interaction coefficients, assembling and solving the mathematical systems,
computing resistance matrices and verifying accuracy and convergence.

### Thermal resistance networks

The library exposes local thermal resistance, delta-circuit resistance and
conductance matrices, together with transformations between equivalent network
representations. The local borehole thermal resistance $R_b$ is also in scope.

A single internal borehole thermal resistance $R_a$ generally cannot describe
all independent thermal interactions in a multiple-pipe configuration. The
common heat exchanger interface therefore excludes $R_a$ and retains access to
the full matrices.

### Borehole heat exchangers

Physical models combine geometry, material and fluid properties, hydraulic
connections and operating conditions to evaluate local thermal and hydraulic
quantities. The initial scope includes single and multiple U-tubes, independent
fluid circuits, coaxial heat exchangers and generalized hydraulic arrangements.

### Hydraulic configurations

Within a heat exchanger, a hydraulic configuration describes fluid channels,
ports, flow directions, junctions, mixing and connections in series or in
parallel. The representation distinguishes connectivity from cross-sectional
geometry and operating conditions.

### Networks and network hydraulics

Networks describe connections between heat exchangers and associated hydraulic
components. Their scope includes mass conservation, pressure differences, flow
distribution, pressure losses, hydraulic power, fluid mixing and energy
conservation. Applications can use the governing relationships and residuals
with their chosen solution procedures.

### Fluid properties

Geothermcore will obtain temperature-dependent thermophysical properties through
[SecondaryCoolantProps](https://pypi.org/project/SecondaryCoolantProps/). Where
appropriate, users can supply properties directly to correlations. Dedicated
fluid property libraries remain responsible for the underlying property
formulations.

## Scope boundaries

### Physical models and solution procedures

Numerical algorithms required to evaluate a physical model are within scope. For
example, the direct multipole method solves a system of equations to
characterize heat transfer in a borehole cross-section. A consuming application
can use those local relationships to solve for fluid temperatures along the
borehole and determine the effective borehole thermal resistance $R_b^*$.

### Outside the initial scope

- Complete axial fluid temperature solvers and evaluation of $R_b^*$.
- Complete coupled thermal network solvers and transient borefield simulations.
- $g$-Function evaluation, temporal superposition and load aggregation.
- Application-specific spatial and temporal discretization algorithms.
- Ground heat transfer solution algorithms.
- General-purpose mathematical bases, interpolation, quadrature, projection and
  numerical discretization frameworks.
- Transient hydraulic network simulation, independent fluid property databases
  and complete geothermal simulation, design or optimization applications.

Individual scientific implementations may use mathematical techniques such as
quadrature internally.

### Potential extensions

Future proposals may address common ground heat transfer kernels, heat source
solutions, additional geometries and heat exchanger technologies, assembly of
local fluid temperature equations, steady-state hydraulic network solvers or
additional hydraulic components. Each proposal requires a separate assessment.

## Architectural principles

Geothermcore is independently installable. Its public interfaces reflect the
physical and mathematical concepts they represent. Applications may adopt the
library independently of one another.

The architecture distinguishes geometry, materials, fluid properties, hydraulic
connectivity, operating conditions, correlations and derived quantities.
Individual components should be independently testable and composable. Scalar
and array-valued representations should share the same mathematical
implementation.

The project uses SI units by default and documents coordinate systems, sign
conventions, quantities and array dimensions. New dependencies and abstractions
should have a demonstrable scientific, computational or maintenance benefit.

## Python Array API compatibility

The [Python Array API standard](https://data-apis.org/array-api/latest/) guides
numerical implementation. Physical objects may contain compatible arrays without
implementing the complete standard themselves.

Numerical operations should preserve the array namespace, device placement and
explicitly requested precision. They should avoid unnecessary transfers, copies
and changes to global backend settings. Each component should document its input
shapes, broadcasting rules and batching behaviour.

Standard compliance, execution with individual libraries, device support,
vectorization, just-in-time compilation, automatic differentiation and lazy
execution require separate verification. Component documentation should identify
tested capabilities and limitations.

A backend-specific implementation may be justified by numerical requirements or
demonstrated performance benefits. Its behaviour and limitations must be
documented and verified.

## Scientific quality and reproducibility

Each model should document its formulation, units, assumptions, boundary
conditions, validity ranges, numerical methods, limitations and references where
applicable.

- **Verification** establishes whether the implementation solves the stated
  mathematical problem. Evidence may include analytical solutions, independent
  calculations, published benchmarks, conservation laws, symmetry, invariance,
  limiting cases and convergence studies.
- **Validation** assesses how well a model represents the physical system using
  suitable experimental or field measurements where available.
- **Regression testing** identifies changes relative to previous results.
  Agreement across versions, applications or backends alone cannot establish
  scientific correctness.

Performance and memory measurements should represent relevant applications.
Optimizations must preserve established accuracy requirements. Document changes
that affect numerical predictions and identify the software version and
computational configuration used to obtain reported results.

## Relationship with existing software

Geothermcore originated from efforts to consolidate common scientific
implementations across geothermal modelling applications.

- [pygfunction](https://github.com/MassimoCimmino/pygfunction) focuses on
  borefield thermal modelling and $g$-function evaluation.
- [geothermsim](https://github.com/MassimoCimmino/geothermsim) focuses on
  transient simulation of geothermal energy systems.
- [SecondaryCoolantProps](https://pypi.org/project/SecondaryCoolantProps/)
  provides thermophysical properties of secondary coolants.

Existing applications provide candidate implementations, reference calculations
and integration cases. Their interfaces and release schedules do not determine
Geothermcore's public API or release schedule.

## Development principles

Development proceeds incrementally. Contributors examine existing scientific
implementations, establish mathematical specifications and acceptance criteria,
and develop functionality together with tests, documentation and examples.
Changes to validated methods should have a demonstrated benefit.

The project records significant scientific and architectural decisions and
distinguishes accepted decisions from exploratory proposals. It welcomes
AI-assisted development under human supervision. Contributors remain responsible
for scientific accuracy, software quality, provenance and licensing.

## Evolution of the project

Proposed extensions are assessed for scientific relevance, independence from
application-specific solution strategies, reusability, scientific maturity,
verifiability, portability and long-term maintenance requirements.

Changes to the mission or scientific boundaries require explicit review and a
documented decision.
