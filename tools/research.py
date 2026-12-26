import asyncio

async def search_source(source: str) -> str:

    print(f"Searching {source}...")

    await asyncio.sleep(2)

    return f"Information collected from {source}"

async def research_topic(topic: str):

    task1 = asyncio.create_task(
        search_source("Wikipedia")
    )

    task2 = asyncio.create_task(
        search_source("Python Documentation")
    )

    task3 = asyncio.create_task(
        search_source("Research Articles")
    )

    results = await asyncio.gather(
        task1,
        task2,
        task3
    )

    return results

async def cancellable_search():

    try:
        print("Research started...")

        await asyncio.sleep(10)

        print("Research completed")

    except asyncio.CancelledError:

        print("Research was cancelled")

        raise


async def test_cancellation():

    task = asyncio.create_task(cancellable_search())

    await asyncio.sleep(2)

    task.cancel()

    try:
        await task

    except asyncio.CancelledError:
        print("Task successfully stopped")

