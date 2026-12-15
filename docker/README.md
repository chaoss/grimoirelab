# Docker images for GrimoireLab

This folder has the files to build the Docker images of GrimoireLab. An image
has GrimoireLab and all its components installed, and runs the `grimoirelab`
command by default.

There are two images:

- `Dockerfile` builds the image of a release, installing GrimoireLab from
  PyPI. This is the image published on Docker Hub as
  [`grimoirelab/grimoirelab`](https://hub.docker.com/r/grimoirelab/grimoirelab).
- `Dockerfile.dev` builds an image with the latest code, installing the
  components from the development branches of their repositories. Use it to
  try changes that aren't released yet.

## Requirements

- [Git](https://git-scm.com/)
- [Docker Engine](https://docs.docker.com/engine/install/)

## Build the image of a release

Run this command from the `docker` folder. `GRIMOIRELAB_RELEASE` is the
version of GrimoireLab to install:

```sh
docker build -f Dockerfile --build-arg GRIMOIRELAB_RELEASE=2.0.0-alpha.2 \
    -t grimoirelab/grimoirelab:2.x .
```

## Build the image with the latest code

Run this command from the `docker` folder:

```sh
docker build -f Dockerfile.dev -t grimoirelab/grimoirelab:dev .
```

Each component is installed from its `main` branch. To use another branch or
tag of a component, set its build argument. For example, to build the
`my-feature` branch of GrimoireLab core:

```sh
docker build -f Dockerfile.dev --build-arg GRIMOIRELAB_CORE_BRANCH=my-feature \
    -t grimoirelab/grimoirelab:dev .
```

These are the build arguments:

| Argument | Component |
| --- | --- |
| `GRIMOIRELAB_CORE_BRANCH` | [GrimoireLab core](https://github.com/chaoss/grimoirelab-core) |
| `GRIMOIRELAB_CHRONICLER_BRANCH` | [Chronicler](https://github.com/chaoss/grimoirelab-chronicler) |
| `GRIMOIRELAB_SORTINGHAT_BRANCH` | [SortingHat](https://github.com/chaoss/grimoirelab-sortinghat) |
| `GRIMOIRELAB_PERCEVAL_BRANCH` | [Perceval](https://github.com/chaoss/grimoirelab-perceval) |
| `GRIMOIRELAB_PERCEVAL_MOZILLA_BRANCH` | [Perceval for Mozilla](https://github.com/chaoss/grimoirelab-perceval-mozilla) |
| `GRIMOIRELAB_PERCEVAL_OPNFV_BRANCH` | [Perceval for OPNFV](https://github.com/chaoss/grimoirelab-perceval-opnfv) |
| `GRIMOIRELAB_PERCEVAL_PUPPET_BRANCH` | [Perceval for Puppet](https://github.com/chaoss/grimoirelab-perceval-puppet) |
| `GRIMOIRELAB_PERCEVAL_WEBLATE_BRANCH` | [Perceval for Weblate](https://github.com/chaoss/grimoirelab-perceval-weblate) |
| `GRIMOIRELAB_TOOLKIT_BRANCH` | [GrimoireLab toolkit](https://github.com/chaoss/grimoirelab-toolkit) |

Docker caches the steps of a build. To get the latest code again, build the
image with `--no-cache`.

## Run the image

The easiest way to run GrimoireLab is with the
[Docker Compose files](../docker-compose/). They run all the services
GrimoireLab needs: MariaDB, Valkey, OpenSearch and the GrimoireLab services.

You can also use the image to run a single command. For example, to fetch the
commits of a Git repository with Perceval:

```sh
docker run --rm grimoirelab/grimoirelab:2.x perceval git https://github.com/chaoss/grimoirelab.git
```
