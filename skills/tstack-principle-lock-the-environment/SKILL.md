---
name: tstack-principle-lock-the-environment
description: Apply when a project is created, a package is added, or a pipeline is run.
---

# Lock the environment, and install R from binaries

Commit a lockfile and restore from it. For R that is `renv.lock` and `renv::restore()`. Add R packages with pak, from the Posit Package Manager binary repository for that operating system, and keep the pak and renv caches so a package is built once. For Python that is `uv.lock` and `uv sync`. The command that runs a workflow records its revision.

## When to apply

When the project is created, when a package is added, and before a pipeline is submitted.

## Why

An unlocked library changes under the script, so a later p-value is not the one that was reported. Installing R from source is slow and stops on a system library the next machine does not have. A workflow without a revision is a different analysis than the one that wrote the counts.

## Example

`.Rprofile` sets the CRAN repo to the Posit Package Manager binary URL for the OS. New packages are added with `pak::pkg_install()`, then `renv::snapshot()`. Python is restored with `uv sync`, and `uv.lock` is committed. The workflow command names a revision.
