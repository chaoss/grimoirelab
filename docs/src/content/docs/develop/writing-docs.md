---
title: Writing documentation
description: How the GrimoireLab documentation is organized, how to write pages for it, and how to preview your changes.
---

This guide explains where the GrimoireLab documentation lives, the conventions every page
follows, and how to preview the site on your computer. Read it before adding or changing a
page.

## Who reads these docs

Most readers are not GrimoireLab developers. They are:

- **software maintainers** following the health of their projects;
- **security teams** assessing the software they depend on;
- **open source community managers** tracking contributors and organizations;
- **researchers** building datasets about software development.

Write for them. Explain what GrimoireLab does for the reader before explaining how it
works inside. Development details belong in the developer pages.

## Where the documentation lives

The site is built from the `docs/` folder of the
[grimoirelab](https://github.com/chaoss/grimoirelab) repository, on the `2.x` branch.

- **Platform pages** (concepts, installation, user guide, APIs, ...) live in
  `docs/src/content/docs/` of that repository.
- **Component pages** (Perceval, Chronicler, SortingHat, ...) live in the `docs/` folder
  of each component's repository. When the site is built, `docs/scripts/collect.py` copies
  them into `src/content/docs/components/<component>/`. Never edit the copies; edit the
  pages in the component's repository.

Each folder becomes a section of the site and each Markdown file becomes a page. Add a
page or a section only when its content is ready; the site doesn't have empty sections or
"coming soon" pages.

## Pages

Pages are Markdown files (`.md`). Use MDX (`.mdx`) only when a page needs components such
as cards or tabs.

Every page starts with a frontmatter block:

```md
---
title: Install GrimoireLab with Docker Compose
description: Run GrimoireLab and all the services it needs on a single machine.
sidebar:
  order: 2
---
```

- `title`: shown as the page heading and in the sidebar. Keep it short and specific.
- `description`: one sentence that summarizes the page. Search engines and link previews
  use it.
- `sidebar.order`: position of the page in its section. Lower numbers go first.

The `title` is the page's only top-level heading, so start sections with `##`. Open the
page with a short paragraph that tells readers what they will learn or achieve.

## Style

- Use plain, direct English. Prefer short sentences and the active voice.
- Address the reader as "you".
- Explain what the reader gets and why it matters before explaining how.
- Define GrimoireLab terms (event, task, individual, ...) the first time a page uses them.
- Write product names as GrimoireLab, Perceval, Chronicler, SortingHat and OpenSearch.
- Don't promise features that don't exist yet.

## Links

Link to other pages with relative links to their Markdown files:

```md
See [how to install GrimoireLab](../install/index.md).
```

The site turns them into the right URLs. Don't write absolute links to pages of this
site (`https://grimoirelab.org/...`); the build doesn't check them, so nobody notices
when they break.

A broken link to a page or a section of a page stops the build, so you find out before
publishing. A link to a Markdown file that doesn't exist is reported as a "relative link";
check the path of the file.

## Asides

Highlight information the reader shouldn't miss with asides:

```md
:::caution
API tokens give access to your accounts. Don't share them or store them in your
repositories.
:::
```

The available types are `note`, `tip`, `caution` and `danger`. Add a title in brackets,
for example `:::tip[Faster updates]`. Use asides for warnings about credentials, rate
limits, data loss and personal data, and don't stack several of them in a row.

## Code and commands

- Always set the language of code blocks: `sh`, `python`, `json`, `yaml`, ...
- Write commands so readers can copy and run them as they are. Don't add a `$` prompt.
- Show the output of a command in a separate block, after explaining it.
- Write values readers must replace in angle brackets and uppercase, such as
  `<GITHUB_TOKEN>`, and explain where to get them.
- Test every command and example before publishing it.
- Use Docker examples for the GrimoireLab platform and `pip` examples for the components
  that can run on their own.

Add a title to a code block when it's the content of a file:

````md
```yaml title="docker-compose.yml"
services:
  mariadb:
    image: mariadb:11.4
```
````

## Images

Save images next to the page that uses them and describe them in the alternative text:

```md
![Jobs of a repository in the GrimoireLab web interface](./repository-jobs.png)
```

Prefer diagrams in SVG format. Crop screenshots to the area that matters.

## Preview the site

You need [Node.js](https://nodejs.org) 24 or later and Python 3.

```sh
cd docs
npm ci
npm run dev
```

Open the address shown in the terminal, usually `http://localhost:4321/`.
The site reloads as you save changes.

To check the site as it will be published, build it:

```sh
npm run build
```

The build fails when a page has invalid frontmatter or a broken link.

### Preview the pages of a component

The site only includes the components listed in `docs/components.json`. By default, it
reads their pages from the git submodules in `src/`. To preview the pages of a local
clone, or of your own branch, set `COMPONENT_DOCS_<COMPONENT>` to its `docs/` folder:

```sh
COMPONENT_DOCS_PERCEVAL=../../perceval/docs npm run dev
```

Changes to component pages are copied when the preview starts; restart it to see new
changes.

## Add the pages of a component

1. Create the `docs/` folder in the component's repository, with an `index.md` page that
   introduces the component.
2. Add the component to `docs/components.json` in the grimoirelab repository:

   ```json
   {
     "perceval": {
       "title": "Perceval",
       "repository": "chaoss/grimoirelab-perceval",
       "branch": "main",
       "submodule": "src/grimoirelab-perceval"
     }
   }
   ```

   `branch` is the branch of the component's repository where its pages are edited.

3. Add a section for the component to the `sidebar` in `docs/astro.config.mjs`.
