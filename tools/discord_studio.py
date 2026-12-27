"""Layout of the zX3no | STUDIOS Discord server, for tools/discord_setup.py:

    DISCORD_BOT_TOKEN=... python tools/discord_setup.py <server id> --profile studio            (dry run)
    DISCORD_BOT_TOKEN=... python tools/discord_setup.py <server id> --profile studio --apply

A studio server: information, community, one category per plugin (Mythras AntiCheat first, then the others),
dev log, tickets, voice, staff. No role gets Administrator: the owner of the server has every permission
anyway, so a stolen staff account can't wipe the server.
"""

from discord_setup import (
    ATTACH_FILES, BAN, CHAT, CONNECT, EMBED_LINKS, EVERYONE, KICK, MANAGE_CHANNELS, MANAGE_MESSAGES,
    MANAGE_ROLES, MANAGE_THREADS, MODERATE_MEMBERS, MOVE_MEMBERS, MUTE_MEMBERS, PUBLIC_THREADS, READ, SEND,
    SEND_IN_THREADS, SPEAK, STREAM, USE_VAD, VIEW, VIEW_AUDIT_LOG, VOICE, ADD_REACTIONS,
    VOICE_CH, NEWS, FORUM,
)

TITLE = "zX3no | STUDIOS"
SITE = "https://mythras.eu"
GITHUB = "https://github.com/zX3noPvP"

# ---- roles, top to bottom ----
STAFF_PERMS = EVERYONE | MODERATE_MEMBERS | MANAGE_MESSAGES | MANAGE_THREADS
ROLES = [
    dict(key="founder", name="👑 Founder", color=0xE5243B, hoist=True, perms=EVERYONE),
    dict(key="admin", name="🛡️ Admin", color=0xF04747, hoist=True,
         perms=STAFF_PERMS | KICK | BAN | VIEW_AUDIT_LOG | MUTE_MEMBERS | MOVE_MEMBERS),
    dict(key="dev", name="🔧 Developer", color=0x9B59B6, hoist=True, perms=STAFF_PERMS),
    dict(key="staff", name="🎫 Support", color=0x3498DB, hoist=True, perms=STAFF_PERMS | MOVE_MEMBERS),
    dict(key="bots", name="🤖 Bots", color=0x5C5C5C, hoist=False, perms=EVERYONE | MANAGE_MESSAGES | EMBED_LINKS),
    dict(key="pro", name="💎 Customer", color=0x1ABC9C, hoist=True, perms=EVERYONE),
    dict(key="beta", name="🧪 Beta Tester", color=0xE67E22, hoist=False, perms=EVERYONE),
    dict(key="partner", name="🤝 Partner", color=0xF1C40F, hoist=True, perms=EVERYONE),
    dict(key="creator", name="🎥 Content Creator", color=0xE91E63, hoist=False, perms=EVERYONE),
    dict(key="ping_news", name="🔔 Announcements", color=0, hoist=False, perms=0, mentionable=True),
    dict(key="ping_updates", name="🔔 Updates", color=0, hoist=False, perms=0, mentionable=True),
]
STAFF = ("admin", "dev", "staff")


# ---- access presets: role key -> (allow, deny) ----
def staff_too(spec, allow=READ | CHAT | MANAGE_MESSAGES | MANAGE_THREADS):
    return {**spec, **{k: (allow, 0) for k in STAFF}}

def readonly():
    """Everyone reads, only staff and bots write."""
    return staff_too({"@everyone": (READ, SEND | SEND_IN_THREADS | PUBLIC_THREADS | ADD_REACTIONS),
                      "bots": (SEND | EMBED_LINKS, 0)})

def open_chat():
    return staff_too({"@everyone": (READ | CHAT, 0)})

def staff_posts():
    """Forum: staff opens the posts, everyone reads and answers in them."""
    return staff_too({"@everyone": (READ | SEND_IN_THREADS, SEND)})

def only(*keys, write=True):
    """Hidden from everyone but these roles and staff."""
    spec = {"@everyone": (0, VIEW | CONNECT)}
    spec.update({k: (READ | (CHAT | VOICE if write else 0), 0 if write else SEND) for k in keys})
    return staff_too(spec, READ | CHAT | VOICE | MANAGE_MESSAGES | MANAGE_THREADS)

def bot_feed():
    """Written only by bots and webhooks (GitHub commits, logs)."""
    return staff_too({"@everyone": (READ, SEND | SEND_IN_THREADS | PUBLIC_THREADS), "bots": (READ | SEND | EMBED_LINKS, 0)},
                     READ)

def staff_only():
    return staff_too({"@everyone": (0, VIEW | CONNECT), "bots": (READ | SEND | EMBED_LINKS, 0)},
                     READ | CHAT | VOICE | MANAGE_MESSAGES)

def staff_log():
    return staff_too({"@everyone": (0, VIEW), "bots": (READ | SEND | EMBED_LINKS | ATTACH_FILES, 0)}, READ)

def ticket_category():
    """The ticket bot makes one channel per ticket here and adds the member to it."""
    return staff_too({"@everyone": (0, VIEW),
                      "bots": (READ | CHAT | MANAGE_CHANNELS | MANAGE_ROLES | MANAGE_MESSAGES | MANAGE_THREADS, 0)})


# ---- layout ----
LAYOUT = [
    dict(name="📌 INFORMATION", perms=readonly(), channels=[
        dict(key="rules", name="📜┃rules", topic="Read before writing · Leggi prima di scrivere"),
        dict(key="welcome", name="👋┃welcome", topic="Welcome to zX3no | STUDIOS"),
        dict(key="announcements", name="📢┃announcements", kind=NEWS, topic="News from the studio"),
        dict(key="plugins", name="🧩┃plugins", topic="Every plugin made by zX3no | STUDIOS"),
        dict(key="get", name="⬇️┃get-the-plugins", topic="Where to download and buy them"),
        dict(key="configs", name="⚙️┃official-configs", topic="Ready-made configurations"),
        dict(key="partners", name="🤝┃partners", topic="Servers and projects we work with"),
        dict(key="links", name="🔗┃links", topic=f"{SITE} · {GITHUB}"),
    ]),
    dict(name="💬 COMMUNITY", perms=open_chat(), channels=[
        dict(key="general", name="💬┃general", topic="English chat", slowmode=3),
        dict(key="italiano", name="🇮🇹┃italiano", topic="Chat in italiano", slowmode=3),
        dict(key="offtopic", name="🎲┃off-topic", topic="Anything else", slowmode=5),
        dict(key="preorder", name="🛒┃pre-order-questions", topic="Questions before you buy"),
        dict(key="commands", name="🤖┃commands", topic="Bot commands"),
        dict(key="suggestions", name="💡┃suggestions", kind=FORUM, topic="Ideas for new plugins or the studio"),
        dict(key="creations", name="🎨┃your-creations", kind=FORUM, topic="Show what you built with our plugins"),
    ]),
    dict(name="🛡️ MYTHRAS ANTICHEAT", perms=open_chat(), channels=[
        dict(key="m_news", name="📢┃mythras-announcements", kind=NEWS, perms=readonly(),
             topic=f"News about Mythras AntiCheat · {SITE}"),
        dict(key="m_updates", name="📦┃mythras-updates", kind=NEWS, perms=readonly(),
             topic=f"Every release · {SITE}/changelog"),
        dict(key="m_general", name="💬┃mythras-general", topic="Talk about Mythras AntiCheat"),
        dict(key="m_tutorials", name="📖┃mythras-tutorials", kind=FORUM, perms=staff_posts(),
             topic="Guides written by the staff, ask questions in the posts"),
        dict(key="m_support", name="🆘┃mythras-support", kind=FORUM, topic="One post per problem"),
        dict(key="m_bugs", name="🐛┃mythras-bugs", kind=FORUM, topic="Steps to reproduce, versions, logs"),
        dict(key="m_falseflags", name="🎯┃mythras-false-flags", kind=FORUM,
             topic="A legit player got flagged? Check, VL, ping, replay"),
        dict(key="m_suggestions", name="💡┃mythras-suggestions", kind=FORUM, topic="New checks and features"),
    ]),
    dict(name="🧩 PLUGINS", perms=open_chat(), channels=[
        dict(key="p_news", name="📢┃plugins-announcements", kind=NEWS, perms=readonly(),
             topic="New plugins and big news"),
        dict(key="p_updates", name="📦┃plugin-updates", kind=NEWS, perms=readonly(), topic="Releases of every plugin"),
        dict(key="p_general", name="💬┃community-support-general", topic="Help between users, staff joins in"),
        dict(key="p_support", name="🆘┃community-support", kind=FORUM, topic="One post per problem, any plugin"),
        dict(key="customer", name="💎┃customer-support", perms=only("pro"),
             topic="Priority support for customers"),
        dict(key="githook", name="🔗┃git-hook", perms=bot_feed(), topic="Commits from GitHub, live"),
    ]),
    dict(name="🛠️ STUDIO", perms=readonly(), channels=[
        dict(key="devlog", name="🛠️┃dev-log", topic="What I'm working on, day by day"),
        dict(key="roadmap", name="🗺️┃roadmap", topic="What's coming next"),
        dict(key="beta", name="🧪┃beta-testing", perms=only("beta", "partner"),
             topic="Test builds before release: test servers only"),
        dict(key="commissions", name="💼┃commissions", topic="Custom plugins on request: open a ticket"),
    ]),
    dict(name="🎫 TICKETS", perms=readonly(), channels=[
        dict(key="tickets", name="🎫┃tickets", topic="Private help: purchases, payments, keys, commissions"),
    ]),
    dict(name="📂 OPEN TICKETS", perms=ticket_category(), channels=[]),
    dict(name="🔊 VOICE", perms=staff_too({"@everyone": (VOICE, 0)}, VOICE | MOVE_MEMBERS | MUTE_MEMBERS), channels=[
        dict(key="lounge", name="🔊 Lounge", kind=VOICE_CH),
        dict(key="coding", name="💻 Coding Live", kind=VOICE_CH,
             perms=staff_too({"@everyone": (VIEW | CONNECT | USE_VAD, SPEAK)}, VOICE | MUTE_MEMBERS)),
        dict(key="voicesupport", name="🆘 Support (wait here)", kind=VOICE_CH,
             perms=staff_too({"@everyone": (VIEW | CONNECT | USE_VAD, SPEAK | STREAM)}, VOICE | MOVE_MEMBERS)),
        dict(key="afk", name="💤 AFK", kind=VOICE_CH, perms={"@everyone": (VIEW | CONNECT, SPEAK)}),
    ]),
    dict(name="🔒 STAFF", perms=staff_only(), channels=[
        dict(key="staffchat", name="🛡️┃staff-chat", topic="Staff only"),
        dict(key="todo", name="📝┃to-do", topic="Things to do, one message each, ✅ when done"),
        dict(key="transcripts", name="📑┃transcripts", perms=staff_log(), topic="Closed tickets, saved by the bot"),
        dict(key="modlog", name="🔨┃mod-log", perms=staff_log(), topic="Warns, timeouts, bans"),
        dict(key="botlog", name="🤖┃bot-log", perms=staff_log(), topic="Logs of the bots"),
        dict(key="staffvoice", name="🛡️ Staff", kind=VOICE_CH),
    ]),
]

SETTINGS = dict(
    verification_level=2,
    explicit_content_filter=2,
    default_message_notifications=1,
    system_channel="welcome",
    afk_channel="afk",
    afk_timeout=900,
    rules_channel="rules",
    updates_channel="modlog",
)

# ---- messages, posted once in empty channels. {#key} channel, {@key} role ----
RED, BLUE, GREEN, TEAL, GOLD, GREY = 0xE5243B, 0x3498DB, 0x3BA55C, 0x1ABC9C, 0xF1C40F, 0x5C5C5C
MESSAGES = {
    "welcome": [dict(color=RED, title="👋 Welcome to zX3no | STUDIOS", description=(
        "Minecraft plugins made with care: **Mythras AntiCheat** and more on the way.\n\n"
        "📜 Read the {#rules}\n"
        "🧩 All the plugins: {#plugins} · ⬇️ Download: {#get}\n"
        "🆘 Need help? {#m_support} or {#p_support}, private questions in {#tickets}\n"
        "🛠️ Follow the work in {#devlog} and {#roadmap}\n"
        "🇮🇹 Parli italiano? Vieni in {#italiano}"))],
    "rules": [
        dict(color=GOLD, title="📜 Rules", description=(
            "**1.** Be respectful. No insults, harassment, racism or discrimination.\n"
            "**2.** No spam, flood, caps or mass pings. Don't ping staff for support.\n"
            "**3.** No advertising without permission, also in DMs to members.\n"
            "**4.** No cracked, leaked or resold copies of our plugins. Sharing a license = license revoked.\n"
            "**5.** No NSFW, gore, or illegal content.\n"
            "**6.** Support goes in the support channels or in a ticket, not in DMs to staff.\n"
            "**7.** English in the main channels, Italian in {#italiano}.\n"
            "**8.** Staff never asks for your password or for payments outside a ticket.\n"
            "**9.** Follow the Discord Terms of Service and Community Guidelines.")),
        dict(color=GOLD, title="🇮🇹 Regolamento", description=(
            "**1.** Rispetto per tutti: niente insulti, molestie, razzismo o discriminazioni.\n"
            "**2.** Niente spam, flood, maiuscole o tag di massa. Non taggare lo staff per supporto.\n"
            "**3.** Niente pubblicità senza permesso, anche in privato ai membri.\n"
            "**4.** Niente copie crackate, leakate o rivendute dei nostri plugin. Condividere una licenza = licenza revocata.\n"
            "**5.** Niente NSFW, gore o contenuti illegali.\n"
            "**6.** Il supporto si chiede nei canali di supporto o in un ticket, non in privato allo staff.\n"
            "**7.** Inglese nei canali principali, italiano in {#italiano}.\n"
            "**8.** Lo staff non chiede mai la tua password né pagamenti fuori da un ticket.\n"
            "**9.** Rispetta i Termini di Servizio e le Linee guida di Discord.")),
    ],
    "plugins": [dict(color=RED, title="🛡️ Mythras AntiCheat", description=(
        "Packet-based anticheat for **Paper / Spigot / Folia 1.21 → 26.x**: movement and combat checks, "
        "a self-learning AI, combat mitigations, replays and staff tools.\n\n"
        "🆓 **Free** · basic movement checks\n"
        "💎 **Pro** · every check, AI, replays, mitigations\n"
        "🧩 **Add-ons** · Anti-XRay, Anti-ESP\n\n"
        f"🌐 {SITE} · 💬 {{#m_general}} · 🆘 {{#m_support}}\n\n"
        "*More plugins coming: see {#roadmap}.*"))],
    "get": [dict(color=TEAL, title="⬇️ Get the plugins", description=(
        f"**Mythras AntiCheat** · {SITE}/download\n"
        "Free: download and use. Pro and add-ons: buy on the website or open a **💳 Billing & Sales** ticket "
        "in {#tickets}.\n\n"
        "⚠️ Download our plugins **only from these links**. Copies from anywhere else can contain malware."))],
    "links": [dict(color=BLUE, title="🔗 Links", description=(
        f"🌐 **Website** · {SITE}\n"
        f"📖 **Docs** · {SITE}/docs\n"
        f"📦 **Changelog** · {SITE}/changelog\n"
        f"🐙 **GitHub** · {GITHUB}\n\n"
        "Pings for news and releases: ask for {@ping_news} or {@ping_updates}."))],
    "partners": [dict(color=GOLD, title="🤝 Partners", description=(
        "Servers and projects we work with will be listed here.\n\n"
        "Want to become a partner? Open a ticket in {#tickets} with your server, players and what you propose."))],
    "commissions": [dict(color=TEAL, title="💼 Commissions", description=(
        "Need a custom plugin or a feature for your server?\n\n"
        "Open a **💳 Billing & Sales** ticket in {#tickets} with:\n"
        "• what the plugin should do\n"
        "• server software and version\n"
        "• your deadline and budget\n\n"
        "You get a quote and the time it needs before any payment."))],
}

# ---- pinned guidelines, one per channel ----
GUIDELINES = {
    "general": dict(color=BLUE, title="📌 #general guidelines", description=(
        "• **English only** here. Italiano? → {#italiano}\n"
        "• **No support here**: use {#m_support}, {#p_support} or a ticket in {#tickets}\n"
        "• No advertising, no drama, keep it friendly\n\nFull rules: {#rules}")),
    "italiano": dict(color=BLUE, title="📌 Linee guida #italiano", description=(
        "• Qui si scrive **in italiano**, per il resto del server si usa l'inglese\n"
        "• **Niente supporto qui**: usa {#m_support}, {#p_support} o un ticket in {#tickets}\n"
        "• Niente pubblicità, niente drama\n\nRegolamento completo: {#rules}")),
    "offtopic": dict(color=BLUE, title="📌 #off-topic guidelines", description=(
        "Anything that isn't about our plugins. The {#rules} still apply.\n\n"
        "• No NSFW, gore, politics or religion\n"
        "• No links to cracks or \"free premium plugins\": they are malware or scams")),
    "preorder": dict(color=TEAL, title="📌 Before you buy", description=(
        "Ask here anything about a plugin before buying: features, versions, compatibility.\n\n"
        "• Check {#plugins} and the docs first\n"
        "• Say your **server software and version** (Paper 1.21.4, Folia...)\n"
        "• Payments and private questions → a **💳 Billing & Sales** ticket in {#tickets}")),
    "commands": dict(color=GREEN, title="📌 Bot commands", description=(
        "Use bot commands here.\n\n"
        "⚠️ **Never write a license key in a normal message**. Bot answers about keys are only visible to you.")),
    "suggestions": dict(color=GOLD, title="📌 How to suggest", description=(
        "1. **Search first**: vote 👍 an idea that exists instead of posting it again\n"
        "2. **One idea per post**, with a clear title\n"
        "3. Explain **the problem** you want to solve, not only the solution\n\n"
        "Staff sets the tag: 📅 Planned, ✅ Done, ❌ Rejected (with the reason).\n"
        "Ideas only for Mythras → {#m_suggestions}")),
    "creations": dict(color=TEAL, title="📌 Share your creations", description=(
        "Show what you made with our plugins: setups, menus, configs, clips.\n\n"
        "• One post per creation, with a screenshot or a video\n"
        "• Say which plugin and version you used\n"
        "• **Hide IP addresses and personal data**\n"
        "• Comments go in the post")),
    "m_general": dict(color=RED, title="📌 #mythras-general guidelines", description=(
        "Talk about Mythras AntiCheat: configs, checks, ideas.\n\n"
        "• A problem? → {#m_support} · a bug? → {#m_bugs} · a false flag? → {#m_falseflags}\n"
        "• 🔒 **Bypasses and exploits: never in public.** Open a ticket in {#tickets}")),
    "m_support": dict(color=GREEN, title="📌 Read before posting", description=(
        f"**Before**: check {SITE}/docs, most answers are there.\n\n"
        "**One post per problem**. Copy this:\n"
        "```\n"
        "Mythras version:\n"
        "Plan:              Free / Pro (+ add-ons)\n"
        "Server:            Paper / Spigot / Folia + version\n"
        "PacketEvents:      version\n"
        "What happens:\n"
        "Logs:              https://mclo.gs link\n"
        "```\n"
        "• **Hide your license key** and IP addresses\n"
        "• Fixed? Set the ✅ Solved tag\n\n🇮🇹 Puoi scrivere anche in italiano.")),
    "m_bugs": dict(color=RED, title="📌 How to report a bug", description=(
        "**One bug per post.** Copy this:\n"
        "```\n"
        "Mythras version:\n"
        "Server:            software + version\n"
        "Steps to reproduce:\n"
        "  1.\n"
        "  2.\n"
        "Expected:\n"
        "Actual:\n"
        "Logs:              https://mclo.gs link\n"
        "```\n"
        "🔒 **Bypasses, crash exploits and security problems: never here.** Open a ticket in {#tickets}.")),
    "m_falseflags": dict(color=GOLD, title="📌 How to report a false flag", description=(
        "A **legit** player got flagged. Copy this:\n"
        "```\n"
        "Check:             name and type (e.g. Reach A)\n"
        "VL / punishment:\n"
        "Player ping:\n"
        "Player client:     version, Lunar/Fabric, ViaVersion?\n"
        "What they did:\n"
        "Mythras version:\n"
        "```\n"
        "A **replay** (Pro) or a video from the player's side helps more than anything.")),
    "m_suggestions": dict(color=GOLD, title="📌 Suggest a check or a feature", description=(
        "• One idea per post, search first\n"
        "• For a new check: which cheat or client, and how it behaves in game\n"
        "• Vote with 👍 / 👎")),
    "m_tutorials": dict(color=BLUE, title="📌 Tutorials", description=(
        "Guides written by the staff. Ask your questions **inside the guide's post**.\n"
        "A guide you'd like to see? → {#m_suggestions}")),
    "p_general": dict(color=GREEN, title="📌 Community support", description=(
        "Users helping users, staff joins in when it can.\n\n"
        "• Say **which plugin and version**, and your server software\n"
        "• Long problems → a post in {#p_support}\n"
        "• Customers have priority in {#customer}")),
    "p_support": dict(color=GREEN, title="📌 Read before posting", description=(
        "**One post per problem**, title with the plugin's name. Copy this:\n"
        "```\n"
        "Plugin + version:\n"
        "Server:            software + version\n"
        "What happens:\n"
        "Logs:              https://mclo.gs link\n"
        "```\n"
        "Fixed? Set the ✅ Solved tag.\n\n🇮🇹 Puoi scrivere anche in italiano.")),
    "customer": dict(color=TEAL, title="📌 Customer support", description=(
        "Priority support for {@pro}. Staff answers here first.\n\n"
        "• Open a **thread** on your message for each problem\n"
        "• **Never post your license key**: we find it from your Discord account\n"
        "• Payments and refunds → a ticket in {#tickets}")),
    "githook": dict(color=GREY, title="📌 git-hook", description=(
        "Commits from GitHub appear here live: what changed in the plugins, as it happens.\n"
        "Read only. Talk about them in {#general}.")),
    "devlog": dict(color=RED, title="📌 Dev log", description=(
        "What I'm working on, day by day: progress, screenshots, test results.\n"
        "React with an emoji, comments in {#general}.")),
    "beta": dict(color=0xE67E22, title="📌 Beta testing", description=(
        "• Beta builds can have bugs: **use them on a test server**, never in production\n"
        "• Report problems in the **thread under the build**, with logs\n"
        "• **Don't share the jars** outside this channel: leaks = role removed")),
    "tickets": dict(color=TEAL, title="🎫 Tickets", description=(
        "A ticket is a **private channel** between you and the staff. Open one with the button below.\n\n"
        "**❓ General Questions** · anything you don't want to ask in public, bypasses and exploits, partnerships\n"
        "**💳 Billing & Sales** · buy a plugin or an add-on, payments, refunds, commissions\n\n"
        "• **One ticket at a time**, write the problem in the first message\n"
        "• **No need to send your license key**\n"
        "• **Staff never asks for your password** or payments outside the ticket\n"
        "• A ticket with no answer from you for 48 hours is closed\n\n"
        "🇮🇹 Puoi scrivere anche in italiano.")),
    "todo": dict(color=GREY, title="📌 To-do", description=(
        "One message per task. React ✅ when it's done, 🔄 when someone is on it.")),
    "transcripts": dict(color=GREY, title="📌 Transcripts", description=(
        "The ticket bot saves here every closed ticket.\n\n"
        "• **Don't delete them**: they are the history of payments and refunds\n"
        "• They contain personal data: **never share them outside the staff**")),
    "modlog": dict(color=GREY, title="📌 Mod log format", description=(
        "One message per action:\n"
        "```\n"
        "User:     @name (ID)\n"
        "Action:   warn / timeout 1h / kick / ban\n"
        "Reason:   rule number + what happened\n"
        "Proof:    message link or screenshot\n"
        "```\n"
        "Warn → timeout → kick → ban. Scams, leaks and NSFW → ban at once.")),
}

FORUM_TAGS = {
    "suggestions": [("Planned", "📅", True), ("Done", "✅", True), ("Rejected", "❌", True)],
    "creations": [("Mythras", "🛡️", False), ("Other plugin", "🧩", False)],
    "m_support": [("Solved", "✅", False), ("Waiting for info", "⏳", True), ("Free", "🆓", False), ("Pro", "💎", False)],
    "m_bugs": [("Investigating", "🔍", True), ("Fixed", "✅", True), ("Not a bug", "❌", True), ("Duplicate", "🔁", True)],
    "m_falseflags": [("Combat", "⚔️", False), ("Movement", "🏃", False), ("World", "🌍", False), ("Fixed", "✅", True)],
    "m_suggestions": [("Planned", "📅", True), ("Done", "✅", True), ("Rejected", "❌", True)],
    "m_tutorials": [("Setup", "⚙️", True), ("Config", "🛠️", True), ("Advanced", "🧠", True)],
    "p_support": [("Solved", "✅", False), ("Waiting for info", "⏳", True)],
}
