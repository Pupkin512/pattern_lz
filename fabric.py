import asyncio
from abc import ABC, abstractmethod

class ProductA(ABC):
    @abstractmethod
    async def run(self) -> str: ...

class ProductB(ABC):
    @abstractmethod
    async def run(self) -> str: ...
    @abstractmethod
    async def interact(self, a: ProductA) -> str: ...

class ProductA1(ProductA):
    async def run(self) -> str:
        await asyncio.sleep(0)
        return "A1"

class ProductB1(ProductB):
    async def run(self) -> str:
        await asyncio.sleep(0)
        return "B1"
    async def interact(self, a: ProductA) -> str:
        return f"B1 + {await a.run()}"

class ProductA2(ProductA):
    async def run(self) -> str:
        await asyncio.sleep(0)
        return "A2"

class ProductB2(ProductB):
    async def run(self) -> str:
        await asyncio.sleep(0)
        return "B2"
    async def interact(self, a: ProductA) -> str:
        return f"B2 + {await a.run()}"

class AbstractFactory(ABC):
    @abstractmethod
    async def create_a(self) -> ProductA: ...
    @abstractmethod
    async def create_b(self) -> ProductB: ...

    async def __aenter__(self): return self
    async def __aexit__(self, *args): pass

class Factory1(AbstractFactory):
    async def create_a(self) -> ProductA: return ProductA1()
    async def create_b(self) -> ProductB: return ProductB1()

class Factory2(AbstractFactory):
    async def create_a(self) -> ProductA: return ProductA2()
    async def create_b(self) -> ProductB: return ProductB2()

async def client(factory: AbstractFactory):
    async with factory:
        a, b = await asyncio.gather(factory.create_a(), factory.create_b())
        print(await a.run())
        print(await b.run())
        print(await b.interact(a))

async def main():
    await client(Factory1())
    await client(Factory2())
