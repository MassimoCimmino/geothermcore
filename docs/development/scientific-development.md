# Scientific development

A reader should be able to follow a physical assumption through the equations,
find the calculation in the source and reproduce a result independently. This
guide explains how to keep that connection intact as Geothermcore evolves.

Use the [project charter](charter.md) to check the scope of a proposal and the
[contribution guidelines](contributing.md) for the issue and pull request
workflow, test conventions and commands. Scale the work to the change. A
correction to a sign convention may need only a short explanation and a
regression test, yet it can affect every calculation that uses the result.

## Specify the scientific problem

For a new model, a public API change or a change to numerical behaviour, start
with an issue. Describe the physical question and the calculation a user needs
to perform. Give a representative case, the expected result or behaviour and the
evidence that would establish success.

Identify the inputs, outputs, units and supported configurations. State which
effects the model includes and where its assumptions break down. Record
unresolved questions separately from accepted requirements. Link a longer
derivation or design proposal if the issue alone would be difficult to review.

Obtain maintainer approval for changes to scientific conventions, architecture
or public interfaces. Record significant decisions and their rationale in the
development documentation.

## Establish the mathematical formulation

Identify the source of each model or correlation. Cite the relevant equation,
table or dataset and its edition when possible. For a new derivation, show how
the assumptions lead to the result. Identify approximations and explain any
departures from the source.

Define symbols, coordinate systems and signs before comparing formulations. Use
SI units unless the interface specifies otherwise. Check dimensions at
intermediate steps as well as in the final expression.

For example, a thermal resistance relating a temperature difference to a total
heat rate has units of K/W. A resistance relating the same temperature
difference to a heat rate per unit length has units of m·K/W. For a uniform
linear heat rate over length $L$, multiply the former resistance by $L$ to
obtain the latter. Comparing the two at unit length alone can hide an error.
Include a case with a different length.

When adapting existing software, reconcile conventions and assumptions before
treating differences as defects. Preserve attribution and identify the source
version used for comparison.

## Define the computational interface

Describe how each mathematical quantity maps to an argument or result. Specify
which axes represent physical components and which represent batches. Include a
shape example when readers could reasonably expect different behaviour.

For a distance calculation, for example, state whether two collections of points
are paired element by element or compared in all combinations. Explain how users
request each supported operation and what shape they receive.

Document how the interface handles invalid inputs, singular configurations and
values outside a correlation's validity range. Specify precision requirements,
array namespace and device behaviour. Keep support claims specific to the
capabilities verified for that component.

## Plan independent verification

Choose reference cases before implementing the calculation. Record their
provenance, units, assumptions and uncertainty or numerical precision. Explain
how the expected error informs the acceptance tolerances.

Combine a check on the magnitude of the result with a check on how it varies.
Consider steady radial conduction through a homogeneous cylindrical pipe wall
with constant conductivity $\lambda_p$, inner radius $r_i$ and outer radius
$r_o$. The resistance per unit length is

$$
R_p = \frac{\ln(r_o/r_i)}{2\pi\lambda_p}.
$$

For $r_i = 0.010$ m, $r_o = 0.020$ m and $\lambda_p = 0.4$ W/(m·K), the
reference expression reduces to $\ln(2)/(0.8\pi)$, approximately $0.27579450019$
m·K/W. For an independent numerical check, prescribe an outward heat rate of 1
W/m and integrate the magnitude of the radial temperature gradient from the
inner to the outer wall. The temperature drop should be approximately
0.27579450019 K. Use a quadrature error estimate appropriate to the precision of
the comparison.

Doubling the conductivity should halve the resistance. Scaling both radii by the
same positive factor should leave it unchanged. Both checks would pass even if
the implementation omitted the factor of $2\pi$. This is why a separate
magnitude check matters.

## Write transparent scientific code

Organize the calculation so that a reader can follow the progression from
physical inputs to the result. Use descriptive names, type annotations and
focused functions. Name intermediate quantities when they clarify physical
meaning, units, array axes or the order of operations.

Explain consequential choices at the point where they occur. Examples include
the treatment of a singular term, a change of variables, a convergence criterion
or a deliberate choice to reuse an intermediate array. Identify the origin of
empirical coefficients and numerical thresholds.

For the pipe wall example, a thin wall can make the radius ratio very close to
one. A possible implementation evaluates the same logarithm as follows.

```python
relative_thickness = (outer_radius - inner_radius) / inner_radius

# Avoid rounding a radius ratio close to one before taking its logarithm.
log_radius_ratio = xp.log1p(relative_thickness)
```

The comment explains why a maintainer should think twice before simplifying the
expression. Verify the choice against high-precision reference values over the
intended range. The reformulation cannot recover a wall thickness already lost
when the input radii were rounded to the same value.

## Document the scientific component

### Source code and implementation comments

Explain how the algorithm evaluates the documented formulation. Where the
mapping is difficult to see, refer to a named equation or section. Keep physical
reasoning that explains a particular branch close to that branch.

### Public API and docstrings

Write NumPy-style docstrings that let users call the interface correctly on
their own. Include units, shapes, broadcasting, conventions, limits and relevant
failure modes. A short defining equation can resolve ambiguity. Use the Notes
section to direct readers to the mathematical reference.

### Mathematical reference

Explain the physical problem, assumptions, governing equations, boundary
conditions and derivation in enough detail for a reader to reproduce the
calculation without reading Python. Discuss the validity of approximations,
numerical evaluation and relevant verification evidence. Cite original sources
and connect symbols to public arguments and results.

Link the docstring to the mathematical reference and the reference back to the
public API. Use stable Sphinx labels so that links survive renumbering. Check
both directions in the rendered documentation when adding or renaming a target.

### Examples

Demonstrate a realistic calculation with reproducible inputs. Interpret the
output in physical terms. If an example serves as a verification case, give the
independent expected result and explain the comparison.

## Verify the implementation

Run the planned cases and investigate discrepancies before adjusting tolerances.
Check applicable limits, symmetries, conservation balances and convergence. For
a defect, include a regression test that exposes the original problem.

Test the intended scalar, batched and broadcast cases. Check Array API
compliance separately from execution with individual libraries. Where relevant,
verify compilation, vectorization and differentiation independently. For shared
inputs, check that derivatives account for every use of a shared parameter.

Differences between backends can reveal portability problems. Agreement alone
cannot establish scientific correctness. Distinguish verification against the
mathematical model from validation against physical measurements.

## Evaluate numerical performance

For significant optimizations, compare the original and proposed algorithms on
representative inputs. Report problem sizes, precision, backend, device and
measurement procedure. Separate compilation from repeated execution and account
for asynchronous work where applicable.

Compare error as well as execution time. Assess memory, temporary allocations
and transfers when they motivate the change. Explain the conditions under which
an optimization helps and any additional complexity it introduces.

## Review scientific changes

Connect the issue, formulation, implementation and tests in the pull request.
Quantify changes in predictions, identify affected cases and explain any
remaining limitations. Distinguish checks performed from proposed follow-up
work. Inspect the rendered equations, links, figures and examples.

## Maintain consistency as the software evolves

When a formulation or convention changes, revisit dependent models, docstrings,
examples, reference data and tests. Preserve the provenance of reference values
and explain any revisions. Record changes that affect users' numerical results
for the release notes, even when the Python interface is unchanged.
