# XMR Discord Price Bot

A minimal Discord bot that shows the live Monero (XMR) price as its status in your server's member list. No commands and no permissions: it just sits in the sidebar and updates.

Price data comes from the [CoinGecko API](https://www.coingecko.com/en/api).

## Features

- Live XMR/USD price as the bot's custom status (e.g. `$342.18`)
- Uses no privileged intents and needs no server permissions
- Keeps the last good price if CoinGecko is unreachable, and restores the status after reconnects
- Small single-file Python app, easy to fork for any other coin

## Setup

### 1. Create the Discord bot

1. Create an application at the [Discord Developer Portal](https://discord.com/developers/applications).
2. On the **Bot** tab, set the username and avatar, then click **Reset Token** and copy the token.
3. Under **OAuth2 → URL Generator**, select the `bot` scope and open the generated URL to add the bot to your server.

### 2. Configure

| Variable | Required | Description |
|---|---|---|
| `DISCORD_TOKEN` | Yes | Your bot token |
| `COINGECKO_API_KEY` | No | Free CoinGecko Demo API key. Recommended on shared hosting. |
| `UPDATE_SECONDS` | No | Update interval. Default: `300` with an API key, `60` without. |

CoinGecko's free Demo plan allows 10,000 calls per month, so the default 5-minute interval with a key stays within it.

### 3. Run

**Locally**

```bash
pip install -r requirements.txt
export DISCORD_TOKEN="your-bot-token"
python main.py
```

**On Railway**

1. Fork this repo.
2. In Railway, create a new project from your fork.
3. Add `DISCORD_TOKEN` (and optionally `COINGECKO_API_KEY`) under the service's **Variables**.

`railway.json` sets the start command and restarts the bot automatically if it stops.

## Tip

To give the bot a colored name in the member list, set a color on its role under **Server Settings → Roles**. Monero orange is `#F26822`.

## License

[MIT](LICENSE)
