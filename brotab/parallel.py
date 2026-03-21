import asyncio
from concurrent.futures import ThreadPoolExecutor


async def _call_parallel_async(functions):
    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor(max_workers=len(functions)) as executor:
        tasks = [
            loop.run_in_executor(executor, func)
            for func in functions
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
    return asyncio.run(_call_parallel_async(functions))
