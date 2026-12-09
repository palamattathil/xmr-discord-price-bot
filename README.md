# XMR Discord Price Bot

Shows Monero's live USD price (from CoinGecko) as the bot's status in the member list:

```
XMR  [APP]
$342.18
```

No commands. It just sits in the sidebar and updates.

## Setup

1. **Create the bot**: go to https://discord.com/developers/applications, then New Application, then **Bot**.
   - Set the bot's **username to `XMR`** (that's the name shown in the list).
   - Upload the Monero logo as the bot's avatar.
   - Click **Reset Token** and copy it.
   - No privileged intents needed.
2. **Invite it**: open OAuth2, then URL Generator, tick scope `bot` (no permissions needed), and open the URL.
3. **Orange name**: in your server, open Server Settings, then Roles, and set the color of the bot's role (auto-named `XMR`) to Monero orange `#F26822`. Turn on *Display role members separately* if you want it pinned in its own section like the BTC one.
4. **Host it on Railway (24/7)**:
   - Put these files in a GitHub repo (`main.py`, `requirements.txt`, `railway.json`, `README.md`).
   - On railway.com: New Project, then Deploy from GitHub repo, then pick the repo.
   - In the service's **Variables** tab add `DISCORD_TOKEN` (required) and `COINGECKO_API_KEY` (recommended, because Railway IPs are shared).
   - It redeploys and the bot comes online. Logs show `Logged in as XMR`.
   - `railway.json` sets the start command and auto-restarts the bot if it crashes. No port or domain is needed.

To run it locally instead:

```bash
pip install -r requirements.txt
export DISCORD_TOKEN="your-bot-token"
python main.py
```

## Update interval

| Setup | Default | Why |
|---|---|---|
| No API key | 60s | Keyless API is rate-limited per IP, no monthly cap |
| CoinGecko Demo key | 300s | Demo keys cap at 10k calls/month |

Override with `UPDATE_SECONDS`. If you host on a shared IP (Replit, some free hosts), get the free Demo key, because keyless limits are shared with everyone else on that IP.
