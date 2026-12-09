import os
import asyncio

import aiohttp
import discord
from discord.ext import tasks

# ---- Config (set these as environment variables) ----
BOT_TOKEN = os.environ.get("DISCORD_TOKEN", "")
# Optional free CoinGecko Demo key (coingecko.com/en/developers/dashboard).
# Without one, requests share CoinGecko's keyless IP-based rate limit.
CG_API_KEY = os.environ.get("COINGECKO_API_KEY", "").strip()
# Demo keys are capped at 10k calls/month, so poll every 5 min with a key
# (~8.6k/month). Keyless has no monthly cap, so 60s is fine.
UPDATE_SECONDS = int(os.environ.get("UPDATE_SECONDS", "300" if CG_API_KEY else "60"))

PRICE_URL = (
    "https://api.coingecko.com/api/v3/simple/price"
    "?ids=monero&vs_currencies=usd"
)
HEADERS = {"accept": "application/json"}
if CG_API_KEY:
    HEADERS["x-cg-demo-api-key"] = CG_API_KEY

# No privileged intents needed: the bot only sets its own status.
client = discord.Client(intents=discord.Intents.none(), status=discord.Status.online)
session: aiohttp.ClientSession | None = None
last_status: str | None = None


async def fetch_xmr_usd() -> float:
    async with session.get(PRICE_URL, headers=HEADERS) as res:
        if res.status == 429:
            raise RuntimeError("CoinGecko rate limit hit (429)")
        res.raise_for_status()
        data = await res.json()
    return float(data["monero"]["usd"])


async def set_status(text: str):
    # CustomActivity shows the bare text under the name ("$342.18"),
    # with no "Playing ..." prefix.
    await client.change_presence(
        status=discord.Status.online,
        activity=discord.CustomActivity(name=text),
    )


@tasks.loop(seconds=UPDATE_SECONDS)
async def update_status():
    global last_status
    try:
        price = await fetch_xmr_usd()
        text = f"${price:,.2f}"
        if text != last_status:
            await set_status(text)
            last_status = text
    except Exception as e:
        # Keep showing the last good price; try again next tick.
        print(f"Price update failed: {e}")


@update_status.before_loop
async def before_update():
    await client.wait_until_ready()


@client.event
async def setup_hook():
    global session
    session = aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=10))
    update_status.start()


@client.event
async def on_ready():
    print(f"Logged in as {client.user} (ID: {client.user.id})")
    # A fresh gateway session drops presence; put the last price back.
    if last_status:
        await set_status(last_status)


async def main():
    if not BOT_TOKEN:
        raise SystemExit("Set the DISCORD_TOKEN environment variable.")
    try:
        async with client:
            await client.start(BOT_TOKEN)
    finally:
        if session:
            await session.close()


if __name__ == "__main__":
    asyncio.run(main())
