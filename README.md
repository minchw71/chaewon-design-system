# Design system sourcekit

A portable, project-local design workflow repository and a separate configurable design-system source pack. This is not an approved brand identity. Nothing has been connected, published, pushed or globally installed.

- [Design-system guide](design-system/GUIDE.md): proposed neutral tokens, components, states and adoption decisions.
- [Routing](docs/ROUTING.md): select one workflow and one visual direction.
- [Claude Code setup](docs/CLAUDE-CODE.md): explicit local commands.
- [Claude Design import](docs/CLAUDE-DESIGN.md): import source files later and review the result.
- [Provenance](PROVENANCE.md), [manifest](manifest.json), [review](review/README.md).

Open design-system/example.html locally for a dependency-free component specimen. CSS and React source are included. No package installation is needed for the HTML example; React examples require a host React project and have not been compiled here.

Upstream skill entries are preserved as inert SKILL.md.txt snapshots, not complete executable installations. Supporting files are deliberately not bundled; the upstream link map records their pinned locations. The project-local wrappers are new, constrained workflows. Three repositories remain on license hold. Reference libraries and video examples are links only. See the manifest for exact status and scope.

Run `python3 tools/verify.py` to validate local integrity. No network or third-party scripts are required. The archive excludes Git metadata, credentials, personal material and downloaded tooling.
