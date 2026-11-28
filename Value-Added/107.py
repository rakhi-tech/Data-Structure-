#Create an asynchronous function add(a, b) that waits for 1 second and returns the sum of two numbers.

#Call the function and print the result.

import asyncio
async def add(a,b):
    await asyncio.sleep(1)
    return a+b
async def main():
    result = await add(3,4)
    print(result)
asyncio.run(main())