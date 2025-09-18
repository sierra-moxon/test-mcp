from pathlib import Path
from fastmcp.resources import FileResource


# 1. Exposing a static file directly
csv_path = Path(__file__).parent / "static" / "data.csv"
csv_resource = FileResource(
    uri=f"file://{csv_path.as_posix()}",
    path=csv_path, # Path to the actual file
    name="test csv file",
    description="The csv we're using to represent a set of garfield characters.",
    mime_type="text/csv"
)

