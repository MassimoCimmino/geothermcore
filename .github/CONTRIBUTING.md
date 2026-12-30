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

Keep dependency changes separate from unrelated edits. When changing
dependencies, update `pyproject.toml`, regenerate `uv.lock` with `uv lock` and
review both files together.

## Implement a scientific change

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

- Give the source and derivation of reference values. Cite the relevant
  publication and identify the equation or dataset when possible.
- Include limiting cases, conservation checks, symmetry or convergence tests as
  appropriate. For a bug fix, add a test that reproduces the defect.
- Justify absolute and relative tolerances using the numerical method, scale and
  precision. Explain any change to a tolerance or reference result.
- Distinguish verification of the equations from validation against physical
  measurements. Agreement between backends alone cannot establish correctness.
- If numerical predictions change, identify affected cases and quantify the
  difference for the release notes.

## Run the checks

Use pytest for quick feedback during development.

```console
uv run --locked pytest -q
uv run --locked pytest --cov=geothermcore --cov-report=term-missing
```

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

To build the documentation with warnings treated as errors, run

```console
uvx --python 3.12 nox --non-interactive -s docs -- -W -E -a
```

Open `docs/_build/html/index.html` to inspect the result. For a live preview,
run `uvx --python 3.12 nox -s docs` and stop the server with Ctrl+C.

Edit this guide in `.github/CONTRIBUTING.md`. The documentation includes that
file directly.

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
