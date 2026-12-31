# easy-tgbot Documentation

This directory contains the documentation for easy-tgbot, built with MkDocs.

## Building the Documentation

To build the documentation locally:

```bash
# Install dependencies
uv sync

# Build the documentation
uv run mkdocs build

# Serve the documentation locally
uv run mkdocs serve
```

## Documentation Structure

- `index.md` - Main documentation page
- `installation.md` - Installation guide
- `cli.md` - CLI reference
- `tui.md` - TUI guide
- `templates.md` - Template information
- `development.md` - Template development guide
- `contributing.md` - Contributing guidelines
- `changelog.md` - Project changelog
- `troubleshooting.md` - Troubleshooting guide

## Customization

The documentation can be customized by editing:

- `mkdocs.yml` - MkDocs configuration
- `stylesheets/extra.css` - Custom CSS styles
- `javascripts/extra.js` - Custom JavaScript

## Publishing to GitHub Pages

The documentation is automatically published to GitHub Pages when the `docs.yml` workflow runs.

## License

The documentation is licensed under the MIT License - see the [LICENSE](../LICENSE) file for details.