# Project governance

## Project leadership

Geothermcore follows a maintainer-led governance model. Massimo Cimmino is the
founding lead maintainer.

The lead maintainer sets the project's scientific direction, oversees its
software architecture, establishes development priorities and plans for the
project's long-term sustainability. The lead maintainer may delegate
responsibility for specific scientific or technical components to other
maintainers.

## Participation

Researchers, developers, engineers, educators, students and users are welcome to
contribute. Contributions include reporting discrepancies, proposing scientific
formulations, providing reference cases, developing software, writing
documentation and examples, and reviewing changes.

Participants follow the project's contribution guidelines, code of conduct and
AI contribution policy.

## Decision-making

The project seeks consensus through open scientific and technical discussion.
Contributors can propose changes and present evidence in GitHub issues and pull
requests. Maintainers evaluate proposals against the project charter,
considering scientific evidence, numerical reliability, usability and the
long-term cost of maintaining the change.

Routine implementation decisions can be resolved during pull request review.
Changes to the public API, software architecture or scientific conventions
require explicit maintainer approval. Significant decisions should be recorded
in the development documentation with their rationale, alternatives considered
and supporting evidence.

When participants cannot reach consensus, the lead maintainer makes the final
decision and explains the reasons for it.

## Scientific responsibility

Contributors must support scientific changes with appropriate documentation and
verification. Changes to equations, physical assumptions, validity ranges or
numerical behaviour require scientific review. Reviewers may request independent
reference calculations, published benchmarks or other evidence appropriate to
the model.

Maintainers are responsible for assessing that evidence before accepting a
change. A change that affects numerical predictions deserves review even when
the public Python interface remains unchanged.

## Contribution acceptance

Contributions to the main branch go through pull requests, applicable automated
checks and human review. Maintainers may request revisions, additional
verification or clarification before accepting a contribution.

While the project has a sole maintainer, that maintainer may review and merge
their own pull requests after the required checks pass. This responsibility
includes reviewing changes prepared by coding agents.

AI tools may assist with development and review under the project's AI
contribution policy. Human maintainers decide whether to accept and merge
changes.

## Maintainer appointment

The lead maintainer may appoint additional maintainers based on sustained
contributions, demonstrated expertise, reliability and commitment to the
project. The scope of each maintainer's responsibilities should be clear to
contributors.

Maintainers may step down at any time. The lead maintainer may revise or
withdraw delegated responsibilities when necessary to protect the integrity and
continuity of the project.

## Releases

Maintainers coordinate scientific verification, documentation and release
preparation. The lead maintainer or a designated maintainer must authorize each
release.

Release notes must identify changes affecting numerical predictions or
established scientific behaviour. They should explain which calculations are
affected and how users can assess the impact on previous results.

## Governance changes

Contributors may propose changes to this governance model as the project and its
community evolve. Proposed changes should be documented and made available for
discussion.

The lead maintainer approves governance changes and is responsible for arranging
leadership succession when necessary.
