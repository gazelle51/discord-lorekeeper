# TODO

1. ~~Sync to git~~
2. Clean up main.py
3. OpenAI key and test
4. Store messages in a file
5. Check message content that comes through
6. Add lore command

# 🧠 Discord Lorekeeper

A Discord bot that remembers server "lore" (conversations, inside jokes and key events) and turns them into structured memory using AI.

---

## ✨ Features

- 🗂️ Capture and store important messages as “lore”
- 🤖 Summarise conversations into clean, readable entries
- 🔍 Query past events using slash commands
- 🧩 Build a persistent memory for your Discord server

---

## 🧪 Example

<update this section\>

**User:**

```
/lore query "minecraft server drama"
```

**Bot:**

```
In April 2026, the server reset caused tension between members after resources were lost. Luke proposed a rebuild, which the group agreed on, leading to a fresh start.
```

---

## 🚀 Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/gazelle51/discord-lorekeeper.git
cd discord-lorekeeper
```

---

### 2. Install dependencies

```bash
uv sync
```

> Requires `uv` installed: https://astral.sh/uv

---

### 3. Set up environment variables

Create a `.env` file in the root based on `sample.env`.

---

### 4. Run the bot

```bash
uv run main.py
```

---

## ⚙️ Commands

<update this section\>

| Command       | Description                     |
| ------------- | ------------------------------- |
| `/lore add`   | Save a message or event as lore |
| `/lore query` | Ask about past events           |
| `/lore list`  | View stored lore entries        |

---

## ⚙️ How It Works

1. Messages are processed and ~~optionally~~ stored as “lore”
2. The OpenAI API summarises and structures the data
3. Queries retrieve and generate responses from stored context

---

## 🧠 Tech Stack

- Python
- discord.py
- OpenAI API
- uv (dependency & environment management)

---

<!-- ## 📁 Project Structure

```id="g5"
.
├── main.py
├── bot/
│   ├── commands/
│   ├── memory/
│   └── ai/
├── pyproject.toml
├── uv.lock
```

--- -->

## ⚠️ Common Issues

**Bot not responding**

- Check `DISCORD_TOKEN`
- Ensure bot has permissions + slash commands synced

**Slash commands not appearing**

- Restart bot or re-invite with correct scopes (`applications.commands`)

**OpenAI errors**

- Verify API key + billing

**Dependency issues**

```bash id="g6"
uv sync --reinstall
```

---

## 🔒 Security

- Never commit `.env`
- Rotate keys if exposed

---

## 🛠️ Roadmap

- [ ] Vector search for smarter retrieval
- [ ] Per-user lore tracking
- [ ] Web UI for browsing lore
- [ ] Better long-term memory handling
