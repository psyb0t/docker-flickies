# Docs and release rules

Prefix: DOC.

## Docs move with the code

- **DOC1:** `README.md` stays a short front door: what it is, the quick start, the Documentation table linking full `https://psyb0t.github.io/docker-flickies/...` URLs (the README is mirrored to Docker Hub, so relative links break), license posture, agent integrations, license and Sponsor. Detail lives in `docs/`, one subject per page. A new docs page gets a row in the README Documentation table and in the `docs/index.md` table.
- **DOC2:** A change a user or agent can see updates the owning docs in the same change:
  - routes, fields, errors, jobs, webhooks, headers: `docs/api.md`;
  - settings: `docs/configuration.md` and `.agents/skills/flickies/references/setup.md`;
  - engines, licenses, `engines.json` fields: `docs/engines.md` and the README box;
  - MCP tools: `docs/mcp.md` and the places in MCP5;
  - images, `/data` layout, weights, prefetch: `docs/deployment.md`;
  - generated clients: `docs/clients.md`;
  - logging: `docs/logging.md`; exposure and limits: `docs/security.md`; new failure messages: `docs/troubleshooting.md`;
  - Make targets, layout, CI: `docs/development.md` and AGENTS.md;
  - anything the skill describes: `.agents/skills/flickies/SKILL.md`.

## The docs site

- **DOC4:** `docs/` contains the Markdown source for the Docusaurus site in `website/`. GitHub Actions deploys the built site to GitHub Pages.
- **DOC5:** After changing docs, run `make docs` and check the built site's links.

## CHANGELOG

- **DOC9:** `CHANGELOG.md` entries go at the top, below the intro: `## [X.Y.Z] - YYYY-MM-DD`, a summary sentence, then bullets, grouped under `### Added`, `### Changed`, `### Fixed` or `### Security` when there is more than one kind.

## Versions, tags and publishing

- **DOC10:** Keep `pyproject.toml`, the lockfile, OpenAPI and generated client metadata, and the plugin versions in sync. `make version`, image tags from `make build`, and `/v1/health` use the package version. The MCP Registry workflow replaces `server.json`'s version placeholder with the release tag.
- **DOC11:** Push the commit to `main`, then push its annotated `vX.Y.Z` tag. The tag workflow waits for that commit's successful `main` build before promoting either image. Start the tag message with `vX.Y.Z`, then a blank line and the release's CHANGELOG notes.
- **DOC12:** Pushing a `v*` tag runs `.github/workflows/pipeline.yml`: it waits for the `main` run, re-tags both images as `vX.Y.Z` and `vX.Y.Z-cuda`, creates the GitHub release, then publishes the skill and plugin to ClawHub and `server.json` to the MCP Registry.
