from config import (
    FLIGHT_TOKEN_URL,
    FLIGHT_BASE_URL,
    FLIGHT_ATK_TOKEN,
    FLIGHT_DEEPLINK,
    DEFAULT_TIMEOUT
)
from emt_client.config import inject_config
from tools_factory.factory import get_tool_factory
from tools_factory.flight.flight_scehma import FlightSearchInput
import asyncio

# Inject configuration BEFORE creating any tools
inject_config({
    'FLIGHT_TOKEN_URL': FLIGHT_TOKEN_URL,
    'FLIGHT_BASE_URL': FLIGHT_BASE_URL,
    'FLIGHT_ATK_TOKEN': FLIGHT_ATK_TOKEN,
    'FLIGHT_DEEPLINK': FLIGHT_DEEPLINK,
})

# Now get the factory - tools will use injected config
factory = get_tool_factory()

print(f'Total tools: {len(factory.list_all_tools())}')

for tool in factory.list_all_tools():
    print(f'- {tool.metadata.name}: {tool.metadata.description}')
#flight_tool = factory.get_tools_by_tags(['flight'])[0]
    #print(flight_tool)
async def search_example():
    flight_tool = factory.get_tools_by_tags(['flight'])[0]
    print(flight_tool)
    result =  await flight_tool.execute( origin="DEL",
    destination="LHR",
    outbound_date="2026-01-15",
    return_date="2026-01-20",
    adults=1,
    children=0,
    infants=0,)
    print(result)
    return result
if __name__ == "__main__":
    res = asyncio.run(search_example())


