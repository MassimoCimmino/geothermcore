#!/usr/bin/env -S uv run --script

# /// script
# dependencies = ["nox>=2025.2.9"]
# ///

"""Development and verification sessions for Geothermcore."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import nox

DIR = Path(__file__).parent.resolve()
PROJECT = nox.project.load_toml()

nox.needs_version = ">=2025.2.9"
nox.options.default_venv_backend = "uv|virtualenv"


@nox.session
def lint(session: nox.Session) -> None:
    """Run repository quality checks with prek."""
    session.install("prek")
    session.run(
        "prek", "run", "--all-files", "--show-diff-on-failure", *session.posargs
    )


@nox.session
def pylint(session: nox.Session) -> None:
    """Run Pylint against the installed package."""
    session.install("-e.", "pylint>=3.2")
    session.run("pylint", "geothermcore", *session.posargs)


@nox.session
def tests(session: nox.Session) -> None:
    """Run the test suite in an isolated environment."""
    test_deps = nox.project.dependency_groups(PROJECT, "test")
    session.install("-e.", *test_deps)
    session.run("pytest", *session.posargs)


@nox.session(python="3.14", reuse_venv=True, default=False)
def docs(session: nox.Session) -> None:
    """Build the documentation and optionally start a live preview.

    Pass --non-interactive to build without starting the preview server.
    The first positional argument specifies the output directory.
    """
    doc_deps = nox.project.dependency_groups(PROJECT, "docs")
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-b", dest="builder", default="html", help="Build target (default: html)"
    )
    parser.add_argument("output", nargs="?", help="Output directory")
    args, posargs = parser.parse_known_args(session.posargs)
    serve = args.builder == "html" and session.interactive

    session.install("-e.", *doc_deps, "sphinx-autobuild")

    shared_args = (
        "-n",  # Enable nitpicky mode.
        "-T",  # Show full tracebacks.
        f"-b={args.builder}",
        "docs",
        args.output or f"docs/_build/{args.builder}",
        *posargs,
    )

    if serve:
        session.run("sphinx-autobuild", "--open-browser", *shared_args)
    else:
        session.run("sphinx-build", "--keep-going", *shared_args)


@nox.session(python="3.14", default=False)
def build_api_docs(session: nox.Session) -> None:
    """Generate API documentation source files."""
    doc_deps = nox.project.dependency_groups(PROJECT, "docs")
    session.install(*doc_deps)
    session.run(
        "sphinx-apidoc",
        "-o",
        "docs/api/",
        "--module-first",
        "--no-toc",
        "--force",
        "src/geothermcore",
    )


@nox.session(default=False)
def build(session: nox.Session) -> None:
    """Build the source distribution and wheel."""
    build_path = DIR.joinpath("build")
    if build_path.exists():
        shutil.rmtree(build_path)

    session.install("build")
    session.run("python", "-m", "build")


if __name__ == "__main__":
    nox.main()
