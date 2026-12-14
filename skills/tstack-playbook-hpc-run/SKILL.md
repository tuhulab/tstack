---
name: tstack-playbook-hpc-run
description: Apply when landing on an HPC cluster, cloud VM, or containerized compute environment to run heavy bioinformatics jobs, pipelines, or large data transfers.
---

# Run bioinformatics work on HPC safely

Do not assume a cluster's scheduler, storage layout, or hardware limits. Discover the actual environment first, gate heavy compute behind local fixture and smoke tests, keep all persistent artifacts and caches off ephemeral storage, and verify outputs before releasing billable resources.

## Steps

### 1. Check existing cluster knowledge first
Before probing from scratch, look for site-specific guidance already available:
- Installed site/infrastructure agent skills (e.g., cluster-specific HPC or transfer skills)
- Project docs (`AGENTS.md`, `CLAUDE.md`, `README.md`, `docs/`, `config/local.yaml.example`)
- System banners and local hints (`/etc/motd`, `/etc/profile.d/`, login welcome notes)

If a site-specific HPC skill is installed for this cluster, follow its portal, mount, and queue rules alongside the gates below.

### 2. Self-discover the system (30-second probe)
Run read-only checks to identify four things before doing any work:

1. **Execution context (login node vs. compute node vs. container):**
   - Check `hostname`, `id`, `uname -a`, container markers (`/.dockerenv`, `/run/.containerenv`, `/proc/1/cgroup`), and scheduler env vars (`env | grep -iE 'SLURM|PBS|LSB|SGE|JOB|KUBERNETES'`).
   - If you are on a shared login/head node, do not run heavy compute, builds, or multi-threaded jobs there—submit to a compute node or interactive allocation.
2. **Queuing / scheduling system:**
   - Detect installed schedulers: `command -v sbatch sinfo qsub qstat bsub` (SLURM, PBS/Torque or SGE, LSF, or none for container/VM interactive platforms).
   - Inspect available partitions/queues, walltime caps, GPU queues, and your active project/account balance (`sinfo`, `sacctmgr`, `qstat -q`, or the platform's job manifest file). Confirm you are charging the right project before submitting.
3. **Real resource allocation (not host hardware):**
   - Read the *allocated* CPUs, RAM, and GPUs from scheduler variables (`SLURM_CPUS_PER_TASK`, `SLURM_MEM_PER_NODE`, `PBS_NP`), cgroup limits (`/sys/fs/cgroup/cpu.max`, `/sys/fs/cgroup/memory.max`), or job parameter JSON—never assume host `lscpu` or `free -h` equals your quota, and check `nvidia-smi` before loading CUDA or requesting GPU code paths.
   - Pin thread counts explicitly (`OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS`, R/Python worker caps) to the job allocation so libraries do not spawn host-wide threads and trigger OOM-kill.
4. **Filesystems (persistent vs. fast scratch vs. ephemeral) and quotas:**
   - Run `df -hT`, inspect `mount` for shared filesystems (`lustre`, `gpfs`, `weka`, `nfs`, `beegfs`, `ceph`), and check `$HOME`, `$TMPDIR`, `$SCRATCH`, `/work`, and project mounts plus quota tools (`quota -s`, `lfs quota`, etc.).
   - Classify each path explicitly: **persistent** (survives job exit—repos, lockfiles, package caches, `results/`, `reports/`), **scratch** (fast temporary I/O, often purged on a schedule—workflow `work/` dirs and temp files), and **ephemeral** (wiped on job end—container `/tmp`, `/home`, or unmounted roots). Never clone repos or write results to ephemeral storage.

### 3. Discover software stack and cluster best practices
- Check available toolchains: `module avail` (Lmod/Environment Modules), container runtimes (`apptainer`, `singularity`, `docker`), workflow engines (`nextflow`, `snakemake`), and language managers (`R`, `uv`, `conda`/`mamba`).
- In non-interactive agent shells, disable environment-module pagers (`MODULES_PAGER=cat PAGER=cat` and `</dev/null`) so `module load` or environment setup scripts do not hang waiting for input, and inspect existing project batch scripts (`slurm`/`pbs`) for site-specific `Rscript --vanilla` / `R_LIBS_USER` or virtualenv activation conventions before debugging package bootstrap errors.
- Never blindly overwrite `MODULEPATH`; append or use the site's standard module tree.
- If the cluster is unfamiliar, check the cluster's official documentation (from `/etc/motd`, host domain, or web docs) for site best practices: scratch purge policies, container image cache directories (`NXF_SINGULARITY_CACHEDIR` / `APPTAINER_CACHEDIR`), binary R package cache locations, and outbound network/proxy restrictions. Record discovered paths in `config/local.yaml` (gitignored) and cluster gotchas in `docs/` so later sessions do not rediscover them.

### 4. Prepare reproducible environments and caches on persistent storage
- Point package and container caches (`RENV_PATHS_CACHE`, `PAK_CACHE`, `UV_CACHE_DIR`, `NXF_SINGULARITY_CACHEDIR`, `APPTAINER_CACHEDIR`) to persistent shared storage so packages and images are fetched once.
- Restore from `renv.lock` or `uv.lock` (`lock-the-environment`), and pin workflow revisions (e.g., `nextflow run nf-core/rnaseq -r <version>`). For Nextflow mechanics, pair with a dedicated workflow skill if installed.

### 5. Gate full runs on fixture and smoke tests
- Run `tests/` (`tests-on-a-fixture`) first; do not submit broken code to a queue.
- For large datasets or multi-hour pipelines, run a tiny smoke test (1–2 samples or a downsampled subset) on a small allocation to verify paths, memory footprint, thread pinning, and output format before scaling up.

### 6. Protect large transfers and SSH hygiene
- Run large data transfers inside a persistent session (`tmux`/`screen`) or a batch transfer job using `rsync`, logging stdout/stderr and verifying source-vs-destination checksums (`md5sum` or `sha256sum`) after completion.
- Never mutate the user's `~/.ssh/config`; pass dynamic ports, hosts, or jump hosts explicitly on the command line or via a project-local script.

### 7. Verify outputs before releasing compute
- Confirm all expected outputs landed on **persistent** storage, run `check-the-step-output` assertions, and verify `results/<step>/run_manifest.yaml` is written.
- Inspect job logs for silent warnings, OOM kills, or truncated outputs.
- Tear down or stop idle interactive allocations once work is verified so compute credits are not burned overnight.

## Done when

- Environment probe confirmed compute node, real CPU/RAM/GPU allocation, thread caps, and persistent output path.
- Fixture test (and smoke run for large jobs) passed before full execution.
- Outputs and `run_manifest.yaml` are verified on persistent storage, transfers are checksummed, and idle interactive allocations are stopped.
