"""Re-point the HE mortar's spawned vehicle to the Vickers HMG (step 3 of README).

Needs FrostyMcpPlugin (Frosty Editor open with your project) and `pip install mcp`.
Set FROSTY_MCP_SERVER to the path of FrostyMcpPlugin's MCP_Server/mcp_frosty.py.
Afterwards run Tools -> Bundle Manager -> Complete Bundles in Frosty, then Ctrl+S and Launch.
"""
import asyncio, json, os, sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = os.environ.get("FROSTY_MCP_SERVER", "mcp_frosty.py")
HE = "Gameplay/Gadgets/Support/Mortar/Mortar_HE"
HE_PROJ = "75ac3b23-4d9c-88d1-baa4-52f32abfdd4d"  # VehicleProjectileEntityData
VICKERS = {"ref_type": "External", "file_guid": "d7f7f905-ac0d-4c0b-a428-a2e047cc95e4",
           "class_guid": "690abb5c-7b7e-4609-b37a-2db46c2f6287",
           "asset": "Gameplay/Vehicles/GBR_VickersHMG/GBR_VickersHMG_Wheeled"}


async def call(s, tool, **args):
    res = await s.call_tool(tool, args)
    return json.loads("".join(getattr(c, "text", "") for c in res.content))


async def main():
    params = StdioServerParameters(command=sys.executable, args=[SERVER])
    async with stdio_client(params) as (r, w):
        async with ClientSession(r, w) as s:
            await s.initialize()
            old = (await call(s, "get_ebx_field", name=HE, class_guid=HE_PROJ, path="Vehicle")).get("value")
            wr = await call(s, "set_ebx_field", name=HE, class_guid=HE_PROJ, path="Vehicle", value=json.dumps(VICKERS))
            new = (await call(s, "get_ebx_field", name=HE, class_guid=HE_PROJ, path="Vehicle")).get("value")
            print("Vehicle:", (old or {}).get("asset"), "->", (new or {}).get("asset"), "| ok" if wr.get("success") else f"| FAIL {wr}")


asyncio.run(main())
