from mcp_server.tools import search_deals


class MCPServer:

    def list_tools(self):

        return [

            {
                "name": "search_deals",
                "description": "Search all CRM deals"
            }

        ]

    def call_tool(self, tool_name):

        if tool_name == "search_deals":

            return search_deals()

        raise Exception("Unknown Tool")