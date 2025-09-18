# test-mcp

A model context protocol (MCP) for interacting with data or tools.

## Installation

Install the package with uv:

```bash
uv sync --dev
```

## Usage

You can run the MCP:

```bash
uv run test-mcp
```

Or install globally and run:

```bash
uvx test-mcp
```

Or import in your Python code:

```python
from test_mcp.main import create_mcp

mcp = create_mcp()
mcp.run()
```

## Development

### Local Setup

```bash
# Clone the repository
git clone https://github.com/sierra-moxon/test-mcp.git
cd test-mcp

# Install development dependencies
uv sync --dev
```


## License

BSD-3-Clause
