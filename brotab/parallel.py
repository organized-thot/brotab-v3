from concurrent.futures import ThreadPoolExecutor
from asyncio import get_event_loop, gather


import asyncio

async def _run_parallel(functions):
    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor(max_workers=len(functions)) as executor:
        tasks = [
            loop.run_in_executor(executor, function)
            for function in functions
        ]
        return await asyncio.gather(*tasks)

def call_parallel(functions):
    """
    Call functions in multiple threads.

    Create a pool of thread as large as the number of functions.
    Functions should accept no parameters (wrap then with partial or lambda).
    """
    if not functions:
        return []
    return asyncio.run(_run_parallel(functions))
