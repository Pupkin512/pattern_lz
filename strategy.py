import asyncio
from abc import ABC, abstractmethod

class Strategy(ABC):
    @abstractmethod
    async def execute(self, data: str) -> str: ...

class StrategA(Strategy):
    async def execute(self, data: str) -> str:
        await asyncio.sleep(1)
        return f"A:{data.upper()}"

class StrategB(Strategy):
    async def execute(self, data: str) -> str:
        await asyncio.sleep(1)
        return f"B:{data[::-1]}"

class Context:
    def __init__(self, strategy: Strategy):
        self._strategy = strategy

    def set_strategy(self, strategy: Strategy):
        self._strategy = strategy

    async def run(self, data: str) -> str:
        return await self._strategy.execute(data)

async def main():
    ctx = Context(StrategA())
    print(await ctx.run("hello"))  

    ctx.set_strategy(StrategB())
    print(await ctx.run("hello"))  