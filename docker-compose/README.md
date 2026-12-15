# Running GrimoireLab with Docker Compose

This folder has the files to run GrimoireLab with
[Docker Compose](https://docs.docker.com/compose/), the easiest way to try
GrimoireLab on your own computer.

## Requirements

- [Git](https://git-scm.com/)
- [Docker Engine](https://docs.docker.com/engine/install/) with the
  [Docker Compose](https://docs.docker.com/compose/install/) plugin
- At least 2 CPUs and 8 GB of memory available for Docker
- Free disk space: OpenSearch stops storing data when the disk is more
  than 95% full

OpenSearch needs a higher limit of memory map areas than the default one of
most Linux systems. On Linux, run this command as `root`:

```sh
sysctl -w vm.max_map_count=262144
```

Docker Desktop, on macOS and Windows, already sets this limit.

## Getting started

1. Clone the repository. GrimoireLab 2.x is in the `2.x` branch:

   ```sh
   git clone -b 2.x https://github.com/chaoss/grimoirelab
   ```

2. Go to the `docker-compose` folder and start the services:

   ```sh
   cd grimoirelab/docker-compose
   docker compose up -d
   ```

3. Open <http://localhost:8000> and sign in with the user `admin` and the
   password `admin`.

The first start takes a few minutes while Docker downloads the images and
GrimoireLab creates its database.

You can change the user and the password with the variables
`GRIMOIRELAB_SUPERUSER_USERNAME` and `GRIMOIRELAB_SUPERUSER_PASSWORD` of the
`grimoirelab_core` service, in `docker-compose.yml`. They are only used the
first time GrimoireLab starts.

## Services

| Service | Description |
| --- | --- |
| `grimoirelab_core` | GrimoireLab server: API and web interface |
| `grimoirelab_core_eventizers` | Workers that fetch the data and turn it into events |
| `grimoirelab_core_archivists` | Workers that store the events in OpenSearch |
| `grimoirelab_core_ushers` | Workers that store the identities of the events in SortingHat |
| `grimoirelab_core_sortinghat_workers` | Workers that run the identity management tasks scheduled by GrimoireLab |
| `sortinghat_worker` | Worker that runs the identity management jobs started from the Identities section |
| `mariadb` | Database of GrimoireLab and SortingHat |
| `valkey` | Job queues and the stream of events |
| `opensearch-node1` | Storage of the events |
| `opensearch-dashboards` | Dashboards to explore the events |
| `nginx` | Web server in front of GrimoireLab |

These are the addresses of the services you can open from your computer:

| Address | Service | User and password |
| --- | --- | --- |
| <http://localhost:8000> | GrimoireLab | `admin` / `admin` |
| <http://localhost:5601> | OpenSearch Dashboards | `admin` / `GrimoireLab.1` |
| <https://localhost:9200> | OpenSearch API | `admin` / `GrimoireLab.1` |

These passwords are only meant for trying GrimoireLab on your own computer.
Change them before running GrimoireLab anywhere else.

## Stopping and restarting

To stop the services and start them again, keeping the data:

```sh
docker compose stop
docker compose start
```

To remove the containers, keeping the data:

```sh
docker compose down
```

To remove the containers and all the data:

```sh
docker compose down -v
```

## Running the latest code

By default, the services run the latest release of GrimoireLab 2.x, the
image `grimoirelab/grimoirelab:2.x`. To run the code that isn't released yet,
build the image with the latest code, as explained in
[the Docker images README](../docker/README.md), and set
`GRIMOIRELAB_IMAGE_TAG` to its tag:

```sh
docker build -f ../docker/Dockerfile.dev -t grimoirelab/grimoirelab:dev ../docker
GRIMOIRELAB_IMAGE_TAG=dev docker compose up -d
```

Set the variable every time you run `docker compose up`, or write
`GRIMOIRELAB_IMAGE_TAG=dev` in a `.env` file in this folder.

## Development environment

`docker-compose-development.yml` only runs the services GrimoireLab needs, so
you can run GrimoireLab itself from its source code:

| Service | Port |
| --- | --- |
| MariaDB | 3306 |
| Valkey | 6379 |
| OpenSearch | 9200 |
| OpenSearch Dashboards | 5601 |

To start them, run:

```sh
docker compose -f docker-compose-development.yml up -d
```
