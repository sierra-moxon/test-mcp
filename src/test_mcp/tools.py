from pathlib import Path
from fastmcp.resources import FileResource

csv_path = Path(__file__).parent / "static" / "data.csv"

csv_resource = FileResource(
    uri="static-data",   # just a unique identifier, no file://
    path=csv_path,
    name="test csv file",
    description="The csv we're using to represent a set of Garfield characters.",
    mime_type="text/csv"
)
mcp.add_resource(csv_resource)
