import asyncio, aiohttp, json, time

with open("config.json") as f: config=json.load(f)
semaphore = asyncio.Semaphore(5)

async def fetch(session, url):
    async with semaphore:
        try:
            async with session.get(url, timeout=config["timeout"]) as r:
                data = await r.json()
                print(f"Downloaded: {url} Status: {r.status}")
                return data
        except Exception as e:
            print(f"Error {url}: {e}")
            return None

async def main():
    start=time.time()
    async with aiohttp.ClientSession() as session:
        tasks=[fetch(session,url) for url in config["api_urls"]]
        results=await asyncio.gather(*tasks)
    print(f"Async download completed in {time.time()-start:.2f}s, Total: {len(results)}")

if __name__=="__main__":
    asyncio.run(main())
