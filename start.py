"""Startpunkt: python start.py  (oder Doppelklick auf Start.bat).

python start.py --mcp startet stattdessen den MCP-Server fuer Claude Code und
Claude Desktop (siehe docs/claude-in-der-app.md).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    if "--mcp" in sys.argv[1:]:
        from advertiser.chat.mcp import main as mcp_main  # noqa: E402

        mcp_main()
    else:
        from advertiser.server import main  # noqa: E402

        main()
