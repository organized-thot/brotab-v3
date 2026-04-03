from concurrent.futures import ThreadPoolExecutor
from asyncio import get_event_loop, gather


import asyncio

def call_parallel(functions):
    """
    Call functions in multiple threads.

    Create a pool of thread as large as the number of functions.
    Functions should accept no parameters (wrap then with partial or lambda).
    """
    async def run():
        with ThreadPoolExecutor(max_workers=len(functions)) as executor:
            loop = asyncio.get_running_loop()
            tasks = [
                loop.run_in_executor(executor, function)
                for function in functions
            ]
            return await asyncio.gather(*tasks)

    return asyncio.run(run())
