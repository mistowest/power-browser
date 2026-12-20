# Roadmap

## Initial foundation (0.1.x)

- [x] Python package and stdio MCP entry point.
- [x] Chromium automation through Playwright.
- [x] Navigation, inspection, click, fill, screenshots, history, and tab management tools.
- [x] Basic public-destination URL policy.
- [x] English, Brazilian Portuguese, and Spanish documentation.
- [x] Initial CI workflow and security tests.
- [ ] Execute CI on GitHub and resolve environment-specific failures.
- [ ] Add integration tests using a local controlled test server.
- [ ] Harden DNS rebinding and redirect handling with request-level address pinning or an equivalent browser network boundary.

## Browser intelligence (0.2.x)

- [ ] Accessibility-tree snapshot and semantic element targeting.
- [ ] Wait-for-element and wait-for-navigation tools.
- [ ] Structured link, form, and table extraction.
- [ ] Download support through an explicit, sandboxed artifact directory and policy.
- [ ] Better screenshot delivery through MCP image content rather than only a local path.
- [ ] Per-tool action limits and configurable domain allowlists.

## Workflow capabilities (0.3.x)

- [ ] Multi-step browser workflows with explicit step boundaries.
- [ ] Safe form submission controls and confirmation gates for consequential actions.
- [ ] Optional persistent sessions with explicit opt-in and isolated storage.
- [ ] Browser console and request diagnostics with secret redaction.
- [ ] Network and page-load observability.

## Distribution (1.0)

- [ ] Versioned configuration schema.
- [ ] Cross-platform packaging and reproducible release artifacts.
- [ ] Security review and documented threat model.
- [ ] Stable tool contracts and compatibility policy.
