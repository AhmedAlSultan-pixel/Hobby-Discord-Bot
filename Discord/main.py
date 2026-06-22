import asyncio
import re

import PIL
import requests
from PIL import Image
from io import BytesIO
import random
import discord
import emoji
import time
import csv
import wikipedia as wiki
from validators import url
import urllib.parse as parser

def gen_volume(vol:int):
    if vol <= 16:
        return f"▁       {vol}%"
    elif vol <= 32:
        return f"▁▂      {vol}%"
    elif vol <= 48:
        return f"▁▂▃     {vol}%"
    elif vol <= 64:
        return f"▁▂▃▄    {vol}%"
    elif vol <= 80:
        return f"▁▂▃▄▅   {vol}%"
    else:
        return f"▁▂▃▄▅▆▇ {vol}%"


def listening(song:str):
    song_str = ""
    for i in song:
        song_str += i+" "
    song_str = song_str.rstrip()
    n = sum([ord(c) for c in song_str])
    random.seed(n-1)
    seconds1 = random.randint(0,9)
    random.seed(n)
    seconds2 = random.randint(0,5), random.randint(0,9)
    mins = random.randint(0,10)
    return f""".\t{song_str}
    0:0{seconds1} ━❍──────── -{mins}:{seconds2[0]}{seconds2[1]}
    ↻     ⊲  Ⅱ  ⊳     ↺
    VOLUME: {gen_volume(random.randint(0,100))}"""

class MyClient(discord.Client):
    async def on_ready(self):
        print('Logged on as', self.user)
        await self.change_presence(status=discord.Status.dnd)

    async def on_message(self, message: discord.Message):
        # don't respond to ourselves
        if message.author == self.user:
            return

        if message.content == 'react':
            await message.add_reaction(emoji.emojize(":thinking:", language="alias"))

        # if message.content == "image":
        #     # hdr = {
        #     #     'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11',
        #     #     'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        #     #     'Accept-Charset': 'ISO-8859-1,utf-8;q=0.7,*;q=0.3',
        #     #     'Accept-Encoding': 'none',
        #     #     'Accept-Language': 'en-US,en;q=0.8',
        #     #     'Connection': 'keep-alive'}
        #     # await message.channel.send(file=urllib.request.urlopen(url.request.Request(url='https://www.hubspot.com/hubfs/Smiling%20Leo%20Perfect%20GIF.gif', headers=hdr)))
        #     image = requests.get("https://cdn.discordapp.com/attachments/497865556846837761/1045690314729455656/20120922EzekielJackson.jpg").content
        #     # with Image.open(BytesIO(image)) as img:
        #     #     img.save(BytesIO(),"jpeg")
        #     #     await message.channel.send(file=discord.File())
        #     with BytesIO() as binary:
        #         Image.open(BytesIO(image)).save(binary, "jpeg")
        #         binary.seek(0)
        #         await message.channel.send(file=discord.File(fp=binary,filename="image.jpeg"))

        if message.content == "type":
            await message.channel.typing()

        if message.content.startswith("song"):
            args = message.content.split(" ")
            await message.channel.send(listening(args[1:]))

        # if message.content.startswith("spotify"):
        #     print(discord.)
        #     for act in user.activities:
        #         print(act)
        #         if isinstance(act, discord.Spotify):
        #             await message.channel.send(embed=discord.Embed.add_field(f"{user} is listening to: {act.title}")
        #                                        .add_field(f"by: {act.artist}").set_image(act.album_cover_url))
        #             await message.channel.send(f"{act.album}")

        if message.content.startswith("avatar"):
            if message.mentions:
                await message.channel.send(embed=discord.Embed(title=f"{message.mentions[0].display_name}'s avatar:")
                                           .set_image(url=message.mentions[0].display_avatar))
            else:
                await message.channel.send(embed=discord.Embed(title=f"{message.author.display_name}'s avatar")
                                           .set_image(url=message.author.avatar))
        
        # test command made to test how working with user IDs works, command sends the date the given user's account was created
        if message.content.startswith("test id"):
            args = message.content.split(" ")
            user = await client.fetch_user(int(args[2]))

            await message.channel.send(user.created_at.date())

        # if message.content.startswith("read"):
        #     args = message.content.split(" ")
        #     if not url(args[1]):
        #         await message.channel.send("no URL found")
        #     req = requests.get(args[1])
        #     with BytesIO() as byte:
        #         img = Image.open(BytesIO(req.content))
        #         from PIL import ImageFilter
        #         img2 = img.filter()
        #         byte.seek(0)
        #         await message.channel.send(file=discord.File(fp=byte, filename="image.png"))

        # Testing working with buttons
        class WikiButtons(discord.ui.View):
            imoges = ["https://upload.wikimedia.org/wikipedia/en/b/bf/GMM_S21_10_Years.jpeg",
                      "https://upload.wikimedia.org/wikipedia/commons/3/3d/Harpella_forficella_Oecophoridae_Tiefwerder_080712.jpg",
                      "https://upload.wikimedia.org/wikipedia/en/4/4e/Discord_screenshot.png"]
            index = 0

            def __init__(self, *, timeout=18):
                super().__init__(timeout=timeout)

            @discord.ui.button(label="<--", style=discord.ButtonStyle.blurple)
            async def gray_button(self, interaction: discord.Interaction, button: discord.ui.Button):
                if self.index != 0:
                    self.index -= 1
                embed = discord.Embed(title="This message has been invaded by an embed!").set_image(url=self.imoges[self.index])
                await interaction.response.edit_message(view=self, embed=embed)

            @discord.ui.button(label="-->", style=discord.ButtonStyle.blurple)
            async def grey_button(self, interaction: discord.Interaction, button: discord.ui.Button):
                if self.index != 2:
                    self.index += 1
                embed = discord.Embed(title="This message has been invaded by an embed!").set_image(url=self.imoges[self.index])
                await interaction.response.edit_message(view=self,embed=embed)


        # Command doesn't seem to work in 2026 due to issues with wikipedia python library (wikipedia library was last updated in 2014)
        if message.content.startswith("wiki"):
            args = message.content[5:]
            user = message.author

            search = wiki.search(args, 5)

            if len(search) == 0:
                await message.channel.send("Page not found...")
                return
            search_result = f"results for \"{args}\":\n"
            for i in range(len(search)):
                search_result += str(i+1)+f"-{search[i]}\n"
            search_result += "(choose the article you want)"
            await message.channel.send(search_result)

            def check(m: discord.Message):
                return m.author == user and m.channel == message.channel and int(m.content) in range(1,len(search)+1)

            try:
                msg = await client.wait_for("message", check=check, timeout=10)
            except asyncio.TimeoutError:
                await message.channel.send("Sorry you didn't answer in time...")
                return
            choice = int(msg.content)-1

            try:
                page = wiki.page(search[choice], auto_suggest=False)
            except wiki.DisambiguationError as e:
                error_msg = "Did you mean?\n"
                numbers = []

                for i in range(10):
                    try:
                        error_msg += str(i+1)+"-"+e.options[i]+"\n"
                        numbers.append(str(i+1))
                    except IndexError:
                        break
                await message.channel.send(error_msg)

                def check(m: discord.Message):
                    return m.author == user and m.channel == message.channel and m.content in numbers

                try:
                    msg = await client.wait_for("message", check=check, timeout=10)
                except asyncio.TimeoutError:
                    await message.channel.send("Sorry you didn't answer in time...")
                    return
                page = wiki.page(e.options[int(msg.content)-1], auto_suggest=False)
            except wiki.PageError:
                await message.channel.send("Page not found...")
                return
            images = page.images


            imgs_copy = images[:]
            for image in imgs_copy:
                if not re.search("\.(png|jpg|jpeg|gif|apng|jfif)$", image):
                    images.remove(image)

            if len(images) == 0:
                await message.channel.send("no images found...")
                return
            if len(images) > 25:
                images = images[:25]
            index = 1

            def footer():
                return f"Page: {index}/{len(images)}"

            embed = discord.Embed(title="file name: "+parser.unquote(images[index-1].split("/")[-1])) \
                .set_image(url=images[index-1]).set_footer(text=footer())
            msg = await message.channel.send(embed=embed)

            await msg.add_reaction("⏪")
            await msg.add_reaction("◀")
            await msg.add_reaction("▶")
            await msg.add_reaction("⏩")

            def check(reaction, user):
                return user == message.author and (
                        str(reaction) == "◀" or str(reaction) == "▶"
                        or str(reaction) == "⏪" or str(reaction) == "⏩") \
                       and reaction.message == msg

            while True:
                try:
                    reaction = await client.wait_for("reaction_add", check=check, timeout=25)
                except asyncio.TimeoutError:
                    await msg.remove_reaction("⏪", self.user)
                    await msg.remove_reaction("◀", self.user)
                    await msg.remove_reaction("▶", self.user)
                    await msg.remove_reaction("⏩", self.user)
                    break
                else:
                    if str(reaction[0]) == "▶":
                        await msg.remove_reaction("▶", user)
                        if index != len(images):
                            index += 1
                        embed = discord.Embed(title="file name: " + parser.unquote(images[index - 1].split("/")[-1])) \
                            .set_image(url=images[index - 1]).set_footer(text=footer())
                        await msg.edit(embed=embed)
                    elif str(reaction[0]) == "◀":
                        await msg.remove_reaction("◀", user)
                        if index != 1:
                            index -= 1
                        embed = discord.Embed(title="file name: " + parser.unquote(images[index - 1].split("/")[-1])) \
                            .set_image(url=images[index - 1]).set_footer(text=footer())
                        await msg.edit(embed=embed)
                    elif str(reaction[0]) == "⏪":
                        await msg.remove_reaction("⏪", user)
                        if index != 1:
                            index = 1
                            embed = discord.Embed(
                                title="file name: " + parser.unquote(images[index - 1].split("/")[-1])) \
                                .set_image(url=images[index - 1]).set_footer(text=footer())
                            await msg.edit(embed=embed)
                    elif str(reaction[0]) == "⏩":
                        await msg.remove_reaction("⏩", user)
                        if index != len(images):
                            index = len(images)
                            embed = discord.Embed(
                                title="file name: " + parser.unquote(images[index - 1].split("/")[-1])) \
                                .set_image(url=images[index - 1]).set_footer(text=footer())
                            await msg.edit(embed=embed)

        class Buttons(discord.ui.View):
            imoges = ["https://upload.wikimedia.org/wikipedia/en/b/bf/GMM_S21_10_Years.jpeg",
                      "https://upload.wikimedia.org/wikipedia/commons/3/3d/Harpella_forficella_Oecophoridae_Tiefwerder_080712.jpg",
                      "https://upload.wikimedia.org/wikipedia/en/4/4e/Discord_screenshot.png"]
            index = 0

            def __init__(self, *, timeout=18):
                super().__init__(timeout=timeout)

            @discord.ui.button(label="<--", style=discord.ButtonStyle.blurple)
            async def gray_button(self, interaction: discord.Interaction, button: discord.ui.Button):
                if self.index != 0:
                    self.index -= 1
                embed = discord.Embed(title="This message has been invaded by an embed!").set_image(url=self.imoges[self.index])
                await interaction.response.edit_message(view=self, embed=embed)

            @discord.ui.button(label="-->", style=discord.ButtonStyle.blurple)
            async def grey_button(self, interaction: discord.Interaction, button: discord.ui.Button):
                if self.index != 2:
                    self.index += 1
                embed = discord.Embed(title="This message has been invaded by an embed!").set_image(url=self.imoges[self.index])
                await interaction.response.edit_message(view=self,embed=embed)
        
        
        if message.content == "button":
            await message.channel.send("this message has buttons", view=Buttons())

        # Command does not work anymore due to discord changing image url structure 
        # (command used to rely on last 3 letters being image type but now image URLs often have other suffixes)
        # could be fixed by changing how the image type is checked
        if message.content.startswith("resize"):
            args = message.content.split(" ")
            try:
                width, height= int(args[1]), int(args[2])
                if width > 3500 or height > 3500:
                    raise Exception
                if width <= 0 or height <= 0:
                    raise ValueError
            except ValueError:
                await message.channel.send("invalid width/height")
            except Exception:
                await message.channel.send("width/height is too high")
            else:
                async with message.channel.typing():
                    embed = discord.Embed(title="resized image:")
                    with BytesIO() as byte:
                        img_type = message.attachments[0].url[-3:]
                        await message.attachments[0].save(byte)
                        with BytesIO() as byte2:
                            try:
                                img = Image.open(byte).resize(size=(width,height))
                            except PIL.UnidentifiedImageError:
                                await message.channel.send("invalid attachment...")
                            else:
                                img.save(byte2, img_type)
                                byte2.seek(0)
                                file = discord.File(fp=byte2, filename="resized."+img_type)
                                embed.set_image(url="attachment://resized."+img_type)
                                await message.channel.send(file=file, embed=embed)

        if message.content == "rr" or message.content == "russian roulette":
            msg = await message.channel.send("😔<:holding_gun:1045652788107018300>")
            time.sleep(1.5)
            luck = random.randint(0,1)

            if luck:
                await msg.edit(content="😲<:holding_gun:1045652788107018300>")
                time.sleep(1)
                await msg.edit(content="😌")
            else:
                await msg.edit(content="😲<:holding_gun:1045652788107018300>💥")
                time.sleep(0.5)
                await msg.edit(content="💀")

        # testing for waiting for to respond within a time limit
        # if message.content == "a":
        #     await message.channel.send("A:")

        #     def check(m: discord.Message):
        #         return m.content.endswith(".") and m.author == message.author and m.channel == message.channel
        #     try:
        #         response = await client.wait_for("message", check=check, timeout=10)
        #     except asyncio.TimeoutError:
        #         await message.channel.send("You didn't answer in time, sorry")
        #     else:
        #         await message.channel.send(response.content+" <-- this doesn't seem to make sense")

        # Command still works fine due to relying on a CSV file
        if message.content == "onion":
            await message.channel.send("Welcome to the Real or Fake? news article game, the rules are simple: blah blah blah")
            while True:
                with open("OnionOrNot.csv", encoding="utf-8") as f:
                    reader = csv.reader(f)
                    rows = list(reader)
                    random.shuffle(rows)
                    question, answer = random.choice(rows)
                    msg = await message.channel.send(question)
                    await msg.add_reaction("👌")
                    await msg.add_reaction("🧢")
                    await msg.add_reaction("🛑")

                    def check(reaction, user):
                        return user == message.author and (
                                    str(reaction) == "👌" or str(reaction) == "🧢" or str(reaction) == "🛑") and reaction.message == msg
                    reaction = await client.wait_for("reaction_add", check=check)

                    if str(reaction[0]) == "🛑":
                        await message.channel.send("Game stopped :)")
                        break

                    if str(reaction[0]) == "👌": user_answer = "0"
                    else: user_answer = "1"

                    if user_answer == answer:
                        await message.channel.send("CORRECT!")
                    else:
                        await message.channel.send("INCORRECT...")


        # Command still works due to relying on a json file but a lot of image URLs seem to be broken
        if message.content.startswith("funko"):
            args = message.content.split(" ")[1:]
            user = message.author

            import funko_retriever as fr
            result = fr.get_funkos(" ".join(args))

            if len(result) == 0:
                await message.channel.send("No funkos found...")
                return

            index = 1
            embed = discord.Embed().set_author(name=user.display_name, icon_url=user.display_avatar)
            embed.add_field(name="Name:", value=result[index-1]["title"])
            series = ", ".join(result[index - 1]["series"])
            if not series:
                series = "N/A"
            embed.add_field(name="Series:", value=series, inline=False)
            embed.set_image(url=result[index-1]["imageName"].replace("www.", "images."))

            def footer(): return f"Page: {index}/{len(result)}"
            embed.set_footer(text=footer())
            msg = await message.channel.send(embed=embed)

            await msg.add_reaction("⏪")
            await msg.add_reaction("◀")
            await msg.add_reaction("▶")
            await msg.add_reaction("⏩")

            def check(reaction, user):
                return user == message.author and (
                        str(reaction) == "◀" or str(reaction) == "▶"
                        or str(reaction) == "⏪" or str(reaction) == "⏩") \
                       and reaction.message == msg

            while True:
                try:
                    reaction = await client.wait_for("reaction_add", check=check, timeout=25)
                except asyncio.TimeoutError:
                    await msg.remove_reaction("⏪", self.user)
                    await msg.remove_reaction("◀", self.user)
                    await msg.remove_reaction("▶", self.user)
                    await msg.remove_reaction("⏩", self.user)
                    break
                else:
                    if str(reaction[0]) == "▶":
                        await msg.remove_reaction("▶", user)
                        if index != len(result):
                            index += 1
                        embed.set_field_at(index=0, name="Name:", value=result[index-1]["title"])
                        series = ", ".join(result[index-1]["series"])
                        if not series:
                            series = "N/A"
                        embed.set_field_at(index=1, name="Series:", value=series, inline=False)
                        embed.set_image(url=str(result[index-1]["imageName"]).replace("www.", "images."))
                        embed.set_footer(text=footer())
                        await msg.edit(embed=embed)
                    elif str(reaction[0]) == "◀":
                        await msg.remove_reaction("◀", user)
                        if index != 1:
                            index -= 1
                        embed.set_field_at(index=0, name="Name:", value=result[index - 1]["title"])
                        series = ", ".join(result[index - 1]["series"])
                        if not series:
                            series = "N/A"
                        embed.set_field_at(index=1, name="Series:", value=series, inline=False)
                        embed.set_image(url=result[index - 1]["imageName"].replace("www.", "images."))
                        embed.set_footer(text=footer())
                        await msg.edit(embed=embed)
                    elif str(reaction[0]) == "⏪":
                        await msg.remove_reaction("⏪", user)
                        if index != 1:
                            index = 1
                            embed.set_field_at(index=0, name="Name:", value=result[index - 1]["title"])
                            series = ", ".join(result[index - 1]["series"])
                            if not series:
                                series = "N/A"
                            embed.set_field_at(index=1, name="Series:", value=series, inline=False)
                            embed.set_image(url=result[index - 1]["imageName"].replace("www.", "images."))
                            embed.set_footer(text=footer())
                            await msg.edit(embed=embed)
                    elif str(reaction[0]) == "⏩":
                        await msg.remove_reaction("⏩", user)
                        if index != len(result):
                            index = len(result)
                            embed.set_field_at(index=0, name="Name:", value=result[index - 1]["title"])
                            series = ", ".join(result[index - 1]["series"])
                            if not series:
                                series = "N/A"
                            embed.set_field_at(index=1, name="Series:", value=series, inline=False)
                            embed.set_image(url=result[index - 1]["imageName"].replace("www.", "images."))
                            embed.set_footer(text=footer())
                            await msg.edit(embed=embed)


        # Command does not work due to dead API
        if message.content.startswith("amiibo"):
            args = message.content.split(" ")[1:]
            prompt = " ".join(args)
            user = message.author

            import amiibo

            result = amiibo.get_amiibo(prompt)

            if len(result) == 0:
                await message.channel.send("No amiibos found...")
                return

            index = 1
            embed = discord.Embed().set_author(name=user.display_name, icon_url=user.display_avatar)
            embed.add_field(name="Name:", value=result[index - 1]["character"])
            embed.add_field(name="Series:", value=result[index - 1]["gameSeries"], inline=False)
            embed.set_image(url=result[index - 1]["image"])

            def footer():
                return f"Page: {index}/{len(result)}"

            embed.set_footer(text=footer())
            msg = await message.channel.send(embed=embed)

            await msg.add_reaction("◀")
            await msg.add_reaction("▶")

            def check(reaction, user):
                return user == message.author and (
                        str(reaction) == "◀" or str(reaction) == "▶") \
                       and reaction.message == msg

            while True:
                try:
                    reaction = await client.wait_for("reaction_add", check=check, timeout=25)
                except asyncio.TimeoutError:
                    await msg.remove_reaction("◀", self.user)
                    await msg.remove_reaction("▶", self.user)
                    break
                else:
                    if str(reaction[0]) == "▶":
                        await msg.remove_reaction("▶", user)
                        if index != len(result):
                            index += 1
                        embed.set_field_at(index=0, name="Name:", value=result[index - 1]["character"])
                        embed.set_field_at(index=1, name="Series:", value=result[index - 1]["gameSeries"], inline=False)
                        embed.set_image(url=str(result[index - 1]["image"]))
                        embed.set_footer(text=footer())
                        await msg.edit(embed=embed)
                    elif str(reaction[0]) == "◀":
                        await msg.remove_reaction("◀", user)
                        if index != 1:
                            index -= 1
                        embed.set_field_at(index=0, name="Name:", value=result[index - 1]["character"])
                        embed.set_field_at(index=1, name="Series:", value=result[index - 1]["gameSeries"], inline=False)
                        embed.set_image(url=result[index - 1]["image"])
                        embed.set_footer(text=footer())
                        await msg.edit(embed=embed)


        # Command still works fine due API still being functional
        if message.content.startswith("skin"):
            args = message.content.split(" ")
            prompt = args[1]

            response = requests.get(f"https://minotar.net/body/{prompt}/100.png")
            if response.status_code == 404:
                await message.channel.send("Skin not found...")
                return
            await message.channel.send(embed=discord.Embed(title=f"**__{prompt}__'s skin:**").set_image(url=f"https://minotar.net/body/{prompt}/100.png"))
            response.close()


intents = discord.Intents.default()
intents.message_content = True
client = MyClient(intents=intents)
client.run("MY BOT'S TOKEN, HIDDEN FOR SAFETY")