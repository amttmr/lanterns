# workshops/protocol.py
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.exceptions import ToolError
from pydantic import BaseModel, ConfigDict

server = FastMCP("North public hours")
HOURS = "The North desk opens at 09:00 on weekdays."


class Passage(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    citation: str
    text: str


@server.tool()
def lookup_policy(code: str) -> Passage:
    """Return the North public weekday opening rule."""
    if code != "HOURS":
        raise ToolError("Unavailable")
    return Passage(citation="north/HOURS/v1#0", text=HOURS)


async def check():
    params = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).resolve()), "--server"],
    )
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            hello = await session.initialize()
            assert hello.capabilities.tools is not None
            catalog = await session.list_tools()
            assert [item.name for item in catalog.tools] == ["lookup_policy"]
            print("found lookup_policy")
            good = await session.call_tool("lookup_policy", {"code": "HOURS"})
            assert not good.isError
            passage = Passage.model_validate(good.structuredContent)
            assert passage.citation == "north/HOURS/v1#0"
            assert passage.text == HOURS
            print(passage.citation, passage.text)
            bad = await session.call_tool("lookup_policy", {"code": "STAFF"})
            assert bad.isError and bad.structuredContent is None
            print("STAFF unavailable")


async def main():
    async with asyncio.timeout(20):
        await check()


if __name__ == "__main__":
    if sys.argv[1:] == ["--server"]:
        server.run(transport="stdio")
    else:
        asyncio.run(main())
