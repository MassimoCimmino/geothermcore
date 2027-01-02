# Contributing to Geothermcore

We welcome bug reports, scientific reference cases, corrections to equations,
improvements to documentation and examples, and contributions to the Python
library. You can contribute without using AI tools.

## Choose how to contribute

For a small correction, open a focused pull request directly. For a new
scientific model, a public API change or a change to numerical behaviour, open
an issue first so that the maintainers can review the proposed approach.

- **Report a bug.** Include a minimal reproducer, expected and observed
  behaviour, the Geothermcore version or commit, Python version and operating
  system. Include the array library, device, data types and shapes when
  relevant.
- **Report a scientific discrepancy.** Give the inputs with units, assumptions,
  sign conventions, reference result and observed result. Identify the source of
  the reference value and explain how you obtained it. A disagreement may
  reflect different conventions or model assumptions.
- **Propose a feature.** Describe the use case, proposed interface, physical
  assumptions, validity range and an independent way to verify the result.
  Identify any decisions that need agreement before implementation.

Keep confidential material and unpublished work out of public reports unless you
have permission to disclose it. Report security concerns privately.

## Set up a local checkout

External contributors can fork the repository and clone their fork. Maintainers
can work on a branch in the project repository. Start from an up-to-date `main`
branch and run the commands below from the repository root.

Install [uv](https://docs.astral.sh/uv/getting-started/installation/). The
following example uses Python 3.12 for development.

```console
git switch -c docs/clarify-units
uv sync --python 3.12 --locked
uv run --locked pytest
```

Choose a branch name that describes your change. The sync command creates
`.venv` and installs Geothermcore in editable mode. You can use `uv run` without
activating the environment.

### Package version

Geothermcore determines its version from Git when the package is built or
installed. The public `geothermcore.__version__` attribute reports the version
recorded in the installed distribution metadata.

An editable installation reflects changes to the Python source immediately, but
its version metadata may become outdated after switching branches, creating
commits or changing tags. To refresh the installed version, run

```console
uv sync --locked --reinstall-package geothermcore
```

For reproducible scientific work using a development checkout, record the Git
commit and check for uncommitted changes.

```console
git rev-parse HEAD
git status --short
```

Record any local modifications that affect the results.

## Python compatibility and dependencies

Geothermcore requires Python 3.12 or later and initially targets CPython. The
project reviews its minimum supported Python version annually, taking guidance
from [Scientific Python SPEC 0](https://scientific-python.org/specs/spec-0000/).

New contributions must remain compatible with the minimum supported Python
version.

### Runtime dependencies

Keep runtime dependencies to a minimum. Each new dependency should have a clear
scientific or technical justification.

When proposing a dependency, consider its maintenance status, licence, numerical
reliability, supported platforms and compatibility with the Python Array API
standard where applicable.

Declare all direct dependencies explicitly. Choose minimum versions based on the
features required and compatibility testing. Avoid upper version limits unless a
known incompatibility requires one.

Keep backend-specific dependencies optional wherever practical. Preserve the
ability to use scientific functionality with different array libraries.

### Development dependencies

Declare testing, documentation and other development dependencies separately
from runtime dependencies.

The repository includes a `uv.lock` file to support reproducible development
environments. The dependency ranges declared in `pyproject.toml` determine the
installation requirements for downstream users.

Keep dependency changes separate from unrelated edits. When changing declared
dependency requirements, update `pyproject.toml`, regenerate `uv.lock` with
`uv lock` and review both files together.

Updates to resolved dependency versions may change only `uv.lock` when the
existing requirements remain appropriate. Review the resulting changes and
verify that the test suite passes.

## Implement a scientific change

Consult the
[scientific development guide](../docs/development/scientific-development.md)
for guidance on connecting the mathematical formulation, implementation,
verification and documentation.

Keep the implementation close to the documented formulation. Use descriptive
names, type annotations and comments that explain physical assumptions or
numerical choices. Document public functions with NumPy-style docstrings.
Specify units, coordinate and sign conventions, valid inputs and limitations.
Use SI units unless the interface explicitly states otherwise.

### Array behaviour

Use the [Python Array API standard](https://data-apis.org/array-api/latest/) for
portable numerical operations. Document input and output shapes, the meaning of
each axis, broadcasting rules and precision requirements. Preserve the input
namespace and device where applicable. Avoid implicit conversion to NumPy and
changes to global backend settings.

Test scalar and batched calculations where supported. Check standard compliance
and individual array libraries separately. Report which capabilities you tested,
including compilation or differentiation when relevant.

### Scientific verification

Choose checks that can detect errors in the implementation. For example, a pipe
wall resistance calculation can be checked against an independently evaluated
analytical result. Doubling the conductivity should also halve the resistance
for fixed geometry. The scaling check alone would miss a constant factor error.

Establish reference results independently of the implementation under test.
Suitable sources include analytical solutions, published reference cases and
independently computed numerical solutions of sufficient accuracy.

- Give the source and derivation of reference values. Cite the relevant
  publication and identify the equation or dataset when possible.
- Document the assumptions, units, sign conventions and applicability of each
  reference case.
- Include limiting cases, conservation checks, symmetry or convergence tests as
  appropriate.
- For a bug fix, add a regression test that reproduces the defect.
- Distinguish verification of the equations from validation against physical
  measurements. Agreement between computational backends alone cannot establish
  correctness.
- If numerical predictions change, identify affected cases and quantify the
  difference for the release notes.

Regression tests against existing implementations help preserve established
behaviour. Where possible, complement them with independent verification of the
underlying scientific formulation.

When using AI tools to generate implementations and tests, independently verify
the expected results and acceptance criteria.

### Numerical tolerances

Choose numerical tolerances according to the precision of the inputs, the
conditioning of the problem, the numerical method and the accuracy of the
reference solution.

- Specify relative and absolute tolerances explicitly for approximate numerical
  comparisons.
- Choose absolute tolerances consistent with the units and magnitude of the
  quantity being tested.
- Consider behaviour near zero and at the boundaries of the applicable range.
- Use exact comparisons for quantities that must agree exactly.
- Explain non-obvious tolerances and justify changes to established tolerances.
- Investigate unexpected discrepancies before relaxing acceptance criteria.

Different numerical methods, data types and computational backends may require
different tolerances. Document the reasons for any differences.

## Write tests

Use pytest and organize tests by scientific component, following the structure
of the Python package where practical. Keep related analytical, regression and
numerical verification cases together.

Name test modules `test_<component>.py` and give test functions descriptive
names that identify the behaviour or property being checked. Include type
annotations in test functions and fixtures.

Use parametrized tests for related input combinations and provide descriptive
case identifiers where useful. Introduce shared fixtures when several tests
require the same setup.

Keep tests deterministic and independent of execution order. If a test requires
random inputs, use a reproducible seed.

### Reference data

Keep small reference cases directly in the test module. For larger reference
datasets, document their origin, generation procedure, units, numerical
precision and applicable licence.

Do not generate expected results using the implementation under test. Explain
and review changes to stored reference results.

### Array API compatibility

Test scientific correctness and computational portability separately. Depending
on the capabilities of the component, verify the following.

- Compliance with the Python Array API standard.
- Execution with each supported array library.
- Scalar inputs, array inputs and supported broadcasting combinations.
- Output shapes, data types and device placement.
- Agreement between batched and individually evaluated cases.
- Compilation, vectorization and automatic differentiation where supported.

Check output shapes independently of numerical agreement. Verify derivatives
against analytical expressions or independent numerical approximations where
practical.

Document any backend-specific limitations and explain skipped or expected
failing tests.

### Test coverage

Measure statement and branch coverage. Review uncovered scientific code and
explain significant reductions in coverage.

Exercise relevant physical regimes, numerical branches, boundary conditions and
error handling. Coverage percentages alone cannot establish scientific
correctness.

Justify explicit coverage exclusions. Avoid excluding executable scientific
expressions or entire computational backends from coverage reporting without a
documented reason.

## Run the checks

Use pytest for quick feedback during development.

```console
uv run --locked pytest -q
```

To measure statement and branch coverage, run

```console
uv run --locked pytest --cov
```

To generate an HTML coverage report, run

```console
uv run --locked pytest --cov --cov-report=html
```

Open `htmlcov/index.html` in a browser to inspect the results.

Use Nox for isolated checks. Run the sessions relevant to your changes. Use
`uvx --python 3.12 nox --list` to see all available sessions.

| Command                           | Purpose                                                              |
| --------------------------------- | -------------------------------------------------------------------- |
| `uvx --python 3.12 nox -s lint`   | Run the configured hooks with prek.                                  |
| `uvx --python 3.12 nox -s pylint` | Run Pylint against the package.                                      |
| `uvx --python 3.12 nox -s tests`  | Install the editable package and test dependencies, then run pytest. |
| `uvx --python 3.12 nox -s build`  | Build a source distribution and wheel in `dist/`.                    |

The test session uses one interpreter per invocation. To check another Python
version, select it explicitly and verify the interpreter in the test output. Nox
installs the declared test dependencies independently of the locked development
environment.

Stage new files before running lint so the hooks can discover them. Some hooks
reformat files. Inspect the changes, stage the intended edits again and rerun
the checks. Installing Git hooks locally is optional.

## Update documentation and examples

Update the API documentation and relevant theory pages when a model changes.
Include an executable example for new public functionality where practical.
Verify scientific references and distinguish computed results from expected
outcomes.

The documentation dependencies require Python 3.13 or later. Both Nox
documentation sessions use Python 3.14, matching CI and Read the Docs. You can
develop and test the library on Python 3.12 without installing the documentation
dependencies.

To build the documentation with warnings treated as errors, run

```console
uvx --python 3.14 nox --non-interactive -s docs -- -W -E -a
```

Open `docs/_build/html/index.html` to inspect the result. For a live preview,
run `uvx --python 3.14 nox -s docs` and stop the server with Ctrl+C.

Read the Docs publishes the
[development documentation](https://geothermcore.readthedocs.io/en/latest/) from
`main` and builds a documentation preview for each pull request. Use the preview
link in the pull request to inspect the rendered pages, including equations,
figures, tables and cross-references. Review the underlying source and verify
scientific and numerical changes independently.

Edit this guide in `.github/CONTRIBUTING.md`. The documentation includes that
file directly.

## Work with the protected branch

The default branch (`main`) is protected. All changes, including documentation
and maintenance changes, must go through a pull request. Develop on a separate
branch and keep it up to date with `main`.

The repository requires a linear commit history and uses squash merging. Choose
a descriptive pull request title because it becomes the commit title on `main`.

Before merging a pull request:

- Verify that the branch is up to date with `main`.
- Verify that the required `CI passed` check succeeds.
- Review the changes and address outstanding feedback.
- Resolve all review conversations.

The `CI passed` check combines the results of the mandatory continuous
integration jobs. When adding a mandatory job to the CI workflow, include it in
the dependencies of the aggregate job so that its result is enforced by branch
protection.

The current governance model allows the lead maintainer to merge a pull request
without an additional approving review. All contributions remain subject to the
project's scientific verification, testing and review requirements.

After merging, synchronize your local `main` branch and remove development
branches that are no longer needed.

## Submit a pull request

Keep each pull request small enough for a reviewer to assess the changes and
supporting evidence together. Use a descriptive title such as
`docs: clarify pipe radius units`. Before committing, inspect the staged changes
with `git diff --cached` and run `git diff --cached --check`.

In the pull request, include the following where applicable.

- The purpose of the change and a link to the related issue.
- Scientific assumptions, sources, expected impact and verification evidence.
- Tests and documentation checks run, results and any outstanding limitations.
- Changes to public interfaces, dependencies or numerical predictions.
- A disclosure of substantive AI assistance.

Explain your decisions and respond personally to reviewer feedback. Maintainers
may request further verification before accepting the change.

## AI assistance and licensing

Follow the
[AI contribution policy](https://github.com/MassimoCimmino/geothermcore/blob/main/AI_POLICY.md).
If you used AI substantively, identify the tools and models, including versions
when available, describe their role and explain how you checked the work. You
are responsible for understanding and verifying the entire submission.

By submitting a contribution, you agree to make it available under the project's
BSD 3-Clause License and confirm that you have permission to do so. Contributors
retain their applicable rights. Identify the origin of reused material and
preserve required notices and attribution.

For general background, see the
[Scientific Python Development Guide](https://learn.scientific-python.org/development/).
