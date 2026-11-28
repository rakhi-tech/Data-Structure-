#Create an asynchronous function that accepts a number, waits for 1 second, and returns whether the number is even or odd.

import asyncio
async def eo(n):
    await asyncio.sleep(1)
    if n % 2==0:
        return "even"
    else:
        return "odd"
async def main():
    result=await eo(9)
    print(result)
asyncio.run(main())
