import asyncio
import os
from typing import Dict, Any
from mcp.server import FastMCP
from mcp import Tool
from mcp_server.tools.task_tools import TaskTools

# Import settings for MCP server port
try:
    from backend.src.config.settings import settings
    MCP_PORT = settings.MCP_SERVER_PORT
except ImportError:
    # Fallback to environment variable or default
    MCP_PORT = int(os.getenv("MCP_SERVER_PORT", "8080"))


class MCPServer:
    """
    MCP (Model Context Protocol) Server for the AI Task Chatbot application.

    This server provides tools for AI agents to interact with the task management system
    while maintaining proper security and user isolation.
    """

    def __init__(self):
        """Initialize the MCP server with available tools."""
        self.server = FastMCP(
            name="AI Task Chatbot MCP Server",
            instructions="A server that provides task management capabilities for an AI assistant."
        )

        self.task_tools = TaskTools()

        # Register all available tools
        self._register_tools()

    def _register_tools(self):
        """Register all available tools with the MCP server."""
        # Register task management tools using the function directly
        # FastMCP will generate schemas from function signatures
        self.server.add_tool(self.task_tools.add_task, name="add_task", description="Add a new task for a user")
        self.server.add_tool(self.task_tools.list_tasks, name="list_tasks", description="List all tasks for a user")
        self.server.add_tool(self.task_tools.update_task, name="update_task", description="Update an existing task for a user")
        self.server.add_tool(self.task_tools.complete_task, name="complete_task", description="Mark a task as completed for a user")
        self.server.add_tool(self.task_tools.delete_task, name="delete_task", description="Delete a task for a user")

    async def start(self, transport: str = "stdio"):
        """
        Start the MCP server asynchronously.

        Args:
            transport: Transport protocol to use ("stdio" or "sse")
        """
        print(f"MCP Server starting with {transport} transport")
        if transport == "stdio":
            await self.server.run_stdio_async()
        elif transport == "sse":
            await self.server.run_sse_async()
        else:
            raise ValueError(f"Unsupported transport: {transport}")

    async def stop(self):
        """Stop the MCP server."""
        # FastMCP doesn't have a stop method, the run loop handles shutdown
        pass

    def get_available_tools(self) -> list:
        """
        Get a list of available tools.

        Returns:
            List of dictionaries describing available tools
        """
        # This would need to be adapted to the actual API
        return []


# Global server instance
mcp_server = MCPServer()


async def main():
    """Main function to start the MCP server."""
    try:
        await mcp_server.start(transport="stdio")
    except KeyboardInterrupt:
        print("\nShutting down MCP server...")


if __name__ == "__main__":
    asyncio.run(main())