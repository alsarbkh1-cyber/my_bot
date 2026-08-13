‏import discord
‏from discord.ext import commands
‏import datetime
‏import asyncio
‏
‏intents = discord.Intents.default()
‏intents.message_content = True
‏intents.members = True
‏
‏bot = commands.Bot(command_prefix="!", intents=intents)
‏
‏@bot.event
‏async def on_ready():
‏    print(f"✅ البوت {bot.user.name} يعمل الآن بكامل الميزات!")
‏
‏# --- 1. الأوامر الإدارية (قفل، فتح، مسح، طرد، حظر، ميوت) ---
‏
‏@bot.command()
‏@commands.has_permissions(manage_channels=True)
‏async def قفل(ctx):
‏    await ctx.channel.set_permissions(ctx.guild.default_role, send_messages=False)
‏    await ctx.send("🔒 **تم قفل القناة.**")
‏
‏@bot.command()
‏@commands.has_permissions(manage_channels=True)
‏async def فتح(ctx):
‏    await ctx.channel.set_permissions(ctx.guild.default_role, send_messages=True)
‏    await ctx.send("🔓 **تم فتح القناة.**")
‏
‏@bot.command()
‏@commands.has_permissions(manage_messages=True)
‏async def مسح(ctx, amount: int = 5):
‏    await ctx.channel.purge(limit=amount + 1)
‏    await ctx.send(f"🧹 **تم مسح {amount} رسالة.**", delete_after=3)
‏
‏@bot.command()
‏@commands.has_permissions(moderate_members=True)
‏async def ميوت(ctx, member: discord.Member, minutes: int = 10, *, reason="بدون سبب"):
‏    duration = datetime.timedelta(minutes=minutes)
‏    await member.timeout(duration, reason=reason)
‏    await ctx.send(f"🔇 **تم إعطاء ميوت لـ {member.mention}.**")
‏
‏@bot.command()
‏@commands.has_permissions(ban_members=True)
‏async def طرد(ctx, member: discord.Member, *, reason="بدون سبب"):
‏    await member.kick(reason=reason)
‏    await ctx.send(f"👞 **تم طرد {member.mention}.**")
‏
‏# --- 2. نظام التذاكر (تكت) ---
‏
‏@bot.command()
‏async def تكت(ctx):
‏    guild = ctx.guild
‏    overwrites = {guild.default_role: discord.PermissionOverwrite(read_messages=False), ctx.author: discord.PermissionOverwrite(read_messages=True, send_messages=True), guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)}
‏    channel = await guild.create_text_channel(f'تذكرة-{ctx.author.name}', overwrites=overwrites)
‏    embed = discord.Embed(title="🎟️ تذكرة جديدة", description=f"أهلاً {ctx.author.mention}، الإدارة ستساعدك قريباً.", color=discord.Color.green())
‏    await channel.send(embed=embed)
‏    await ctx.send(f"✅ **تم إنشاء التذكرة: {channel.mention}**")
‏
‏# --- 3. نظام تقديم الإدارة ---
‏
‏@bot.command()
‏async def تقديم(ctx):
‏    await ctx.author.send("📩 **أهلاً بك! ما هو عمرك؟**")
‏    def check(m): return m.author == ctx.author and isinstance(m.channel, discord.DMChannel)
‏    age = await bot.wait_for('message', check=check)
‏    await ctx.author.send("📩 **ما هي خبرتك في الإدارة؟**")
‏    exp = await bot.wait_for('message', check=check)
‏    log_channel = discord.utils.get(ctx.guild.text_channels, name="طلبات-الإدارة")
‏    if log_channel:
‏        embed = discord.Embed(title="📝 طلب تقديم جديد", color=discord.Color.blue())
‏        embed.add_field(name="المقدم", value=ctx.author.mention, inline=False)
‏        embed.add_field(name="العمر", value=age.content, inline=False)
‏        embed.add_field(name="الخبرة", value=exp.content, inline=False)
‏        await log_channel.send(embed=embed)
‏        await ctx.author.send("✅ **تم إرسال طلبك للإدارة.**")
‏    else:
‏        await ctx.author.send("❌ **عذراً، لم أجد قناة اسمها 'طلبات-الإدارة' في السيرفر.**")
‏
‏# --- ضع التوكن هنا في السطر بالأسفل ---
‏bot.run("MTUzNzM3NjY4ODYxMzM1OTcwNg.Gnfd-a.u1FBDnuepj1qvqXPPKoGGHxTBAHPSK1T7dIEgI")
‏
