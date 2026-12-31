# Running GrimoireLab with docker-compose

This folder host configuration files to run GrimoireLab using 
[docker-compose](https://docs.docker.com/compose/), one of the 
easiest way to get started with GrimoireLab.

# Requirements

* A [Git](https://git-scm.com/) client
* [Docker Engine](https://docs.docker.com/install/) and [Docker Compose v2](https://docs.docker.com/compose/install/) (the `docker compose` command).
  The compose file has no `version:` key, so the legacy standalone `docker-compose` (v1) needs to be 1.27.0 or later.
* Recommended, at least, 2CPUs, 8GB memory RAM, and 2GB SWAP (MacOS users can manage it with [Docker client for Mac](https://hub.docker.com/editions/community/docker-ce-desktop-mac))

For example, in one of my latest demos, I was using:
```console
root@qiskit-6fc71ea6:~# git --version
git version 2.17.1
root@qiskit-6fc71ea6:~# free
              total        used        free      shared  buff/cache   available
Mem:        8167996     3463652      128844        1440     4575500     4413328
Swap:             0           0           0
root@qiskit-6fc71ea6:~# du -hs /
du: cannot access '/proc/2234/task/2234/fd/4': No such file or directory
du: cannot access '/proc/2234/task/2234/fdinfo/4': No such file or directory
du: cannot access '/proc/2234/fd/3': No such file or directory
du: cannot access '/proc/2234/fdinfo/3': No such file or directory
26G     /
```
**Note**: `free` and `du` are Linux utilities to display amount of free and used 
memory in the system, and to estimate file space usage, respectively.

You should ensure [enough virtual memory for OpenSearch](https://docs.opensearch.org/latest/install-and-configure/install-opensearch/index/#important-settings) 
(one of GrimoireLab components). You can do it running the following command as `root` in Linux or as administrator user in MacOS:

## Linux
```console
sysctl -w vm.max_map_count=262144
```

## Linux with SELinux (Fedora, RHEL, CentOS...)

With SELinux enforcing, the containers are denied access to the configuration
files mounted from this repository. Add the `:z` option to those mounts in
`docker-compose.yml`, so Docker or Podman relabels them for container access:

```yaml
    mordred:
      volumes:
        - ../default-grimoirelab-settings/setup.cfg:/home/grimoire/conf/setup.cfg:z
        - ../default-grimoirelab-settings/projects.json:/home/grimoire/conf/projects.json:z
        - ./logs:/home/grimoire/logs:z
    ...
    nginx:
      volumes:
        - ../default-grimoirelab-settings/nginx.conf.template:/etc/nginx/templates/default.conf.template:z
        - ../default-grimoirelab-settings/uwsgi_params:/etc/nginx/uwsgi_params:z
        - sortinghat-static:/sortinghat:ro
```

Don't add `:z` to the default `/tmp/` logs mount: relabeling a system directory
can break other software on the host (see "Configure the SELinux label" in
[Docker's bind mounts documentation](https://docs.docker.com/engine/storage/bind-mounts/)). Use a dedicated directory instead, like
`./logs` above, created before starting the containers and writable by the user
the container runs as (UID 1000):

```console
mkdir logs
sudo chown 1000:1000 logs
```

With rootless Podman, the container users are mapped to other IDs on the host,
so change the owner from inside the user namespace instead:

```console
mkdir logs
podman unshare chown 1000:1000 logs
```

## Mac
```
$ screen ~/Library/Containers/com.docker.docker/Data/vms/0/tty
(then run:) sysctl -w vm.max_map_count=262144
```

Remember also to assign proper resources to Docker through the UI. 8GB Memory and 2GB Swap should work.

![](./mac-docker-configuration.png)

# Getting started in 3 steps

1. Clone this project:
```console
git clone https://github.com/chaoss/grimoirelab
```

2. By default, this repository comes with some configuration files in [`default-grimoirelab-settings`](../default-grimoirelab-settings).
These files are the minimum set up to analyze git activity in this repository. If you want to analyze a different project with a different
set of repositories and data sources, you need to modify [`projects.json`](../default-grimoirelab-settings/projects.json) and
[`setup.cfg`](../default-grimoirelab-settings/setup.cfg) files. See [below](#more-information) more information about these files format.

3. Access to [`docker-compose`](./) folder and deploy GrimoireLab running this command:
```console
cd grimoirelab/docker-compose
docker compose up -d
```

If everything goes well, data will be gathered and processed. To get access to
them, go to `http://localhost:8000/`. To get access:
* User: `admin`
* Password: `GrimoireLab.1`

To manage contributors profile information with [SortingHat](https://github.com/chaoss/grimoirelab-sortinghat),
go to `http://localhost:8000/identities/`. To get access:
* User: `admin`
* Pass: `admin`

**Note**: you can change user and password in the `docker-compose.yml` file.

The GrimoireLab and SortingHat images use `latest` by default, while the other
services (MariaDB, Valkey, OpenSearch, nginx) are pinned. To run a specific
GrimoireLab release instead, set `GRIMOIRELAB_VERSION` (see the
[available tags](https://hub.docker.com/r/grimoirelab/grimoirelab/tags)):
```console
GRIMOIRELAB_VERSION=1.21.0 docker compose up -d
```

This version doesn't come with visualizations. You need to manually import the dashboards
from [Sigils repository](https://github.com/chaoss/grimoirelab-sigils/tree/main/panels/json/opensearch_dashboards)
or create your own.

# More information

* [The `projects.json` file format](https://github.com/chaoss/grimoirelab-sirmordred#projectsjson-)
* [The `setup.cfg` file format](https://github.com/chaoss/grimoirelab-sirmordred#setupcfg-)
* Getting API tokens for different services:
  * [GitHub](https://help.github.com/en/articles/creating-a-personal-access-token-for-the-command-line)
  * [GitLab](https://docs.gitlab.com/ee/user/profile/personal_access_tokens.html)
  * [Slack](https://get.slack.help/hc/en-us/articles/215770388-Create-and-regenerate-API-tokens)

## Common questions

### How to stop and restart deployed software infrastructure?

There might be 2 potential scenarios:

1. If you want to do a simple configuration change and restart the platform:
```console
docker compose restart
```
2. If you want to destroy current deployed configuration, and after some changes,
start from fresh one:
```console
docker compose down
```
and once they are *down*:
```console
docker compose up -d
```
