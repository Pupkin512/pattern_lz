import asyncio
from abc import ABC, abstractmethod

class Flyweight(ABC):
    def __init__(self, intrinsic: str):
        self._intrinsic = intrinsic  

    @abstractmethod
    async def operation(self, extrinsic: str) -> str: ...

class ConcFlyweight(Flyweight):
    async def operation(self, extrinsic: str) -> str:
        await asyncio.sleep(1)
        return f"{self._intrinsic} | {extrinsic}"

class FlyweightFactor:
    def __init__(self):
        self._cache: dict[str, Flyweight] = {}

    async def get(self, intrinsic: str) -> Flyweight:
        if intrinsic not in self._cache:
            self._cache[intrinsic] = ConcFlyweight(intrinsic)
        return self._cache[intrinsic]

    def count(self) -> int:
        return len(self._cache)

class Context:
    def __init__(self, flyweight: Flyweight, extrinsic: str):
        self._flyweight = flyweight
        self._extrinsic = extrinsic

    async def run(self) -> str:
        return await self._flyweight.operation(self._extrinsic)

async def main():
    factory = FlyweightFactor()

    f1 = await factory.get("TYPE_A")
    f2 = await factory.get("TYPE_B")
    f3 = await factory.get("TYPE_A")

    contexts = [
        Context(f1, "obj1"),
        Context(f2, "obj2"),
        Context(f3, "obj3"),
    ]

    results = await asyncio.gather(*(c.run() for c in contexts))
    print(*results, sep="\n")
    print("flyweights in memory:", factory.count())
