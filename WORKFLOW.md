# Home Insights integration

## Architecture

Home Assistant Core hosts the integration. The component derives insights in-process. Packaging scripts assemble the distributable component from the same source.

- [custom_components](custom_components)
- [tests](tests)
- [scripts](scripts)
- [docs](docs)
- [uv.lock](uv.lock)

## Decision 001 · Verification boundary

Keep the integration in Core to avoid a second service and redundant authentication. Check lint, formatting, runtime tests and packaging together.

## Developer checks

Run **Verify** in [Zed tasks](.zed/tasks.json) from this directory. The catalog is the command source. Review the [project constraints](AGENTS.md) before edits. Review changes and context through the Workflow tasks.
