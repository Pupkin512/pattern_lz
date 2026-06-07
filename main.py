import asyncio, fabric, flyweight, strategy

def main():
    asyncio.run(fabric.main())
    asyncio.run(flyweight.main())
    asyncio.run(strategy.main())


if __name__ == "__main__":
    main()
