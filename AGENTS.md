# Working on Geothermcore

Geothermcore is a scientific Python library for modelling geothermal energy
systems. Keep changes within the [project charter](docs/development/charter.md).
Distinguish implemented functionality from planned capabilities.

## Before editing

- Read the request, relevant issue or approved specification, and affected code,
  tests and documentation. Inspect the current branch and working tree. Preserve
  unrelated changes.
- Follow the [contribution guidelines](.github/CONTRIBUTING.md),
  [governance](GOVERNANCE.md) and [AI policy](AI_POLICY.md). Use
  [pyproject.toml](pyproject.toml) and [noxfile.py](noxfile.py) for the current
  package requirements and development commands.
- Follow the
  [scientific development guide](docs/development/scientific-development.md)
  when implementing or reviewing a scientific component.
- For a new scientific model, public API change or change to numerical
  behaviour, start with an issue. When asked to draft one, use the appropriate
  [issue form](.github/ISSUE_TEMPLATE/). Include the scientific motivation,
  proposed behaviour, supporting references, acceptance criteria and open
  decisions. Keep confidential material out of public drafts.
- For substantial or ambiguous work, propose a plan covering the affected
  interfaces, implementation and independent verification. Obtain approval for
  changes to architecture, public APIs and scientific conventions. Reuse
  decisions already approved for the task.
- Implement a well-defined, authorized task directly. Resolve routine details
  within scope. If conflicting assumptions could change scientific predictions,
  explain the discrepancy and obtain a decision before proceeding with that
  part.

## Write readable scientific code

Write code that a scientist can follow from the inputs to the result. Make each
important computational step and the reason for choosing it clear.

- Use descriptive names, type annotations and focused functions. Keep the order
  of operations close to the documented formulation where practical. Use named
  intermediate quantities when they clarify units, array axes or physical
  meaning.
- Explain non-obvious choices where they occur. Examples include a stable
  reformulation, a limiting case, a convergence threshold, an axis permutation
  or a deliberate trade-off between memory and computation.
- Explain how a physical assumption affects the implementation when needed to
  understand a branch or calculation. Keep derivations and extended physical
  explanations in the scientific documentation.
- Identify the origin and purpose of empirical coefficients and thresholds. Link
  non-obvious algorithms to a named formulation or stable documentation label.
  Avoid comments that merely repeat an operation.
- Preserve readability when optimizing. Compare accuracy and performance on
  representative inputs and document any change in numerical behaviour.

## Document the interface and the science

- Use NumPy-style docstrings for public functions. Explain what the operation
  computes, the inputs and outputs, units, shapes, conventions, validity limits
  and relevant failure modes. Use SI units unless explicitly stated otherwise.
- Make the interface usable from its docstring alone. Where useful, add a short
  Notes section linking to the relevant mathematical reference with a Sphinx
  cross-reference. Include a defining equation when it resolves an ambiguity.
- Maintain the mathematical formulation in the documentation under
  [docs/](docs/). Explain the physics, assumptions, notation, equations,
  derivation where useful, range of validity, numerical method and sources.
  Connect the documented quantities to the API and explain material differences
  between the published formulation and the implementation.
- Update the relevant theory, API documentation and examples together. Verify
  equation references and links in the rendered documentation. Use Canadian
  English in new prose.

## Preserve array behaviour

Use the Python Array API standard for portable operations. Document axis
meanings, broadcasting and precision requirements. Preserve the array namespace,
device and requested precision where applicable. Avoid implicit NumPy
conversions, unnecessary copies and changes to global backend settings.

Verify scalar and batched behaviour where supported. Assess standard compliance,
individual backends, compilation, vectorization and automatic differentiation
separately. Claim only capabilities supported by evidence.

## Verify the result

- Establish expected values independently of the implementation. Record their
  source or derivation, assumptions, units, precision and tolerance rationale.
  Agreement between backends alone cannot establish scientific correctness.
- Check applicable limits, invariants, conservation and convergence. Add a
  regression test for a defect. Investigate discrepancies before changing
  tolerances or reference data. Quantify changes to existing predictions.
- Distinguish verification against equations from validation against physical
  measurements. Identify unverified hypotheses and limitations explicitly.
- Run focused checks first, then the checks relevant to the change from the
  repository root. Inspect the final diff, including automatic formatting.

| Check                | Command                                                       |
| -------------------- | ------------------------------------------------------------- |
| Tests                | `uv run --locked pytest -q`                                   |
| Branch coverage      | `uv run --locked pytest --cov`                                |
| Repository hooks     | `uvx --python 3.12 nox -s lint`                               |
| Strict documentation | `uvx --python 3.14 nox --non-interactive -s docs -- -W -E -a` |

Check that new files are included in verification. Hooks may skip untracked
files. If staging is outside the authorized task, check those files separately
or report the gap. Consult the contribution guidelines for additional checks.

## Hand over the work

- Work on a development branch. Keep changes focused and reviewable. Stage,
  commit, push or publish only as authorized. Human maintainers decide on
  scientific acceptance, merges and releases.
- Summarize changes, verification performed, numerical results where relevant,
  skipped checks and remaining limitations. Scale the report to the task.
- When drafting a pull request, use the repository template, link the issue and
  disclose substantive AI assistance. Identify tools and model versions when
  available, the work performed and the verification actually completed. Leave
  human review claims for the contributor to confirm.
- Follow the [security policy](SECURITY.md) for suspected vulnerabilities.
  Respect confidentiality, attribution and licence obligations throughout.
