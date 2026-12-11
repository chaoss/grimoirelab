#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Copyright (C) GrimoireLab Developers
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <http://www.gnu.org/licenses/>.
#

"""Collect the documentation of GrimoireLab components.

Each component keeps its documentation in the `docs/` folder of its
own repository. GrimoireLab includes the components as git submodules
under `src/`. This script copies the pages and images of the
components listed in `components.json` to
`src/content/docs/components/<name>/`, so they are built as part of
the site.

Each entry of `components.json` looks like this:

    "perceval": {
        "title": "Perceval",
        "repository": "chaoss/grimoirelab-perceval",
        "branch": "main",
        "submodule": "src/grimoirelab-perceval"
    }

Set `COMPONENT_DOCS_<NAME>` to read a component's documentation from
another folder; for example, a local clone or a pull request:

    COMPONENT_DOCS_PERCEVAL=../../perceval/docs npm run dev

Pages get an `editUrl` in their frontmatter that points to the file
in the component's repository, unless they already define one.
"""

import json
import os
import pathlib
import re
import shutil
import sys

DOCS_DIR = pathlib.Path(__file__).resolve().parent.parent
REPOSITORY_DIR = DOCS_DIR.parent
CONFIG_FILE = DOCS_DIR / 'components.json'
TARGET_DIR = DOCS_DIR / 'src' / 'content' / 'docs' / 'components'

ENV_PREFIX = 'COMPONENT_DOCS_'
PAGE_SUFFIXES = {'.md', '.mdx'}
ASSET_SUFFIXES = {'.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp', '.avif'}
IGNORED_FILES = {'README.md'}
REQUIRED_FIELDS = ('title', 'repository', 'branch', 'submodule')


class CollectError(Exception):
    """Error raised when the documentation can't be collected."""


def env_variable(name):
    """Name of the variable that overrides the docs folder of a component."""

    return ENV_PREFIX + re.sub(r'[^A-Z0-9]', '_', name.upper())


def load_components(config_file):
    """Read and validate the list of components."""

    try:
        with open(config_file, encoding='utf-8') as fd:
            components = json.load(fd)
    except (OSError, ValueError) as exc:
        raise CollectError(f"unable to read {config_file}: {exc}")

    if not isinstance(components, dict):
        raise CollectError(f"{config_file} must contain an object of components")

    for name, component in components.items():
        missing = [field for field in REQUIRED_FIELDS if not component.get(field)]
        if missing:
            raise CollectError(f"component '{name}' is missing: {', '.join(missing)}")

    variables = {env_variable(name) for name in components}
    unknown = [var for var in os.environ
               if var.startswith(ENV_PREFIX) and var not in variables]
    if unknown:
        raise CollectError(f"no component in {config_file.name} matches "
                           f"{', '.join(sorted(unknown))}")

    return components


def source_dir(name, component):
    """Folder where the documentation of a component is found."""

    override = os.environ.get(env_variable(name))
    if override:
        return pathlib.Path(override).resolve()
    return REPOSITORY_DIR / component['submodule'] / 'docs'


def add_edit_url(text, url, filename):
    """Add `editUrl` to the frontmatter of a page, unless it has one."""

    match = re.match(r'---\r?\n(.*?)^---[ \t]*$', text, re.DOTALL | re.MULTILINE)
    if not match:
        raise CollectError(f"{filename}: missing frontmatter; "
                           "every page needs at least a 'title'")

    if re.search(r'^editUrl\s*:', match.group(1), re.MULTILINE):
        return text

    first_line = text.index('\n') + 1
    return text[:first_line] + f"editUrl: {url}\n" + text[first_line:]


def collect_component(name, component):
    """Copy the pages and images of a component; return the number of pages."""

    source = source_dir(name, component)
    if not source.is_dir():
        raise CollectError(f"documentation of '{name}' not found in {source}")

    target = TARGET_DIR / name
    edit_base = (f"https://github.com/{component['repository']}"
                 f"/edit/{component['branch']}/docs")
    pages = 0

    for path in sorted(source.rglob('*')):
        relative = path.relative_to(source)

        if not path.is_file() or path.name in IGNORED_FILES:
            continue
        if any(part.startswith(('.', '_')) for part in relative.parts):
            continue

        suffix = path.suffix.lower()
        destination = target / relative

        if suffix in PAGE_SUFFIXES:
            text = path.read_text(encoding='utf-8')
            text = add_edit_url(text, f"{edit_base}/{relative.as_posix()}", path)
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(text, encoding='utf-8')
            pages += 1
        elif suffix in ASSET_SUFFIXES:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, destination)

    if not pages:
        raise CollectError(f"no pages found for '{name}' in {source}")

    print(f"{name}: {pages} pages collected from {source}")
    return pages


def main():
    try:
        components = load_components(CONFIG_FILE)

        shutil.rmtree(TARGET_DIR, ignore_errors=True)

        if not components:
            print("No components to collect")
            return 0

        for name, component in components.items():
            collect_component(name, component)
    except CollectError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == '__main__':
    sys.exit(main())
