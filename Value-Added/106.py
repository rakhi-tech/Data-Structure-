#Create an asynchronous function cube(n) that returns the cube of a number after waiting for 2 seconds.

#Test the function with at least three different numbers.
import asyncio
async def cube(n):
    await asyncio.sleep(2)
    return n*n*n
async def main():
    for num in [3,5,6]:
    
     result = await cube(num)
     print(result)
asyncio.run(main())