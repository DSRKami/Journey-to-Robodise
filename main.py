# This code is based on the following example:
# https://discordpy.readthedocs.io/en/stable/quickstart.html#a-minimal-bot

import discord
import os
import asyncio
from discord.ext import commands
from keep_alive import keep_alive
from replit import db

keep_alive()

## Setting Bot Prefix
bot = commands.Bot(command_prefix='.')

## Says When Bot is Ready
@bot.event
async def on_ready():
    print(f'{bot.user.name} is ready!')

## Help Command
@bot.command()
async def support(ctx):
    help_embed = discord.Embed(title="Help - Command List", color=0x7289da)
    help_embed.add_field(name=".template", value="Generates a template of the Character Profile.", inline=False)
    help_embed.add_field(name=".begin", value="Displays the synopsis of the world.", inline=False)
    help_embed.add_field(name=".create", value="Starts character creation process.", inline=False)
    help_embed.add_field(name=".profile <character_name>", value="Displays the character profile.", inline=False)
    help_embed.add_field(name=".inventory display <character_name>", value="Displays the inventory of a character.", inline=False)
    help_embed.add_field(name=".edit <attribute>", value="Edits a specific attribute of the character.", inline=False)
    help_embed.add_field(name=".list_profiles", value="Lists all character profiles.", inline=False)
    help_embed.add_field(name=".delete", value="Deletes the character profile.", inline=False)
    help_embed.add_field(name=".inventory add <character name> <item name> <item description> <item image URL>", value="Adds an item to the character's inventory.", inline=False)
    help_embed.add_field(name=".inventory remove <character name> <item name>", value="Removes an item from the character's inventory.", inline=False)
    help_embed.add_field(name=".inventory show <character name> <item name>", value="Displays an item from the character's inventory.", inline=False)
    await ctx.send(embed=help_embed)

# Define a command to generate the three embeds
@bot.command()
async def template(ctx):
    # Create the first embed (Basic Information)
    basic_info_embed = discord.Embed(
        title="hunter_name",
        description=
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Mattis molestie a iaculis at erat pellentesque adipiscing.",
        color=0x7289da)
    basic_info_embed.set_author(name="Basic Information")
    basic_info_embed.add_field(
        name="Physical Description",
        value=
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Mattis molestie a iaculis at erat pellentesque adipiscing."
    )
    basic_info_embed.add_field(name="Age", value="XX", inline=True)
    basic_info_embed.add_field(name="Birthdate", value="DD/MM", inline=True)
    basic_info_embed.add_field(name="Height", value="XX'XX", inline=True)
    basic_info_embed.add_field(name="Weight", value="XXX", inline=True)

    # Create the second embed (Personal Information)
    personal_info_embed = discord.Embed(
        title="hunter_name",
        description=
        "**Personality** • ─┉─ ╮\nLorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Mattis molestie a iaculis at erat pellentesque adipiscing.",
        color=0x7289da)
    personal_info_embed.set_author(name="Personal Information")
    personal_info_embed.add_field(
        name="Talents",
        value=
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Mattis molestie a iaculis at erat pellentesque adipiscing."
    )
    personal_info_embed.add_field(
        name="Reason for Abyssal Selection",
        value=
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Mattis molestie a iaculis at erat pellentesque adipiscing."
    )

    # Create the third embed (Appearance)
    appearance_embed = discord.Embed(author="Appearance", color=0x7289da)
    appearance_embed.set_image(
        url=
        "https://cdn.discordapp.com/attachments/1105088160033153124/1170558597378359396/1665px-No-Image-Placeholder.png?ex=65597aa5&is=654705a5&hm=57656f9a6f178537ad3ad2a7652f92458aa6d1fb893f30e4857248f24e5b09a5&"
    )

    # Send the three embeds in the same channel where the command was invoked
    await ctx.send(embed=basic_info_embed)
    await ctx.send(embed=personal_info_embed)
    await ctx.send(embed=appearance_embed)


# Begin Character Creation Process
@bot.command()
async def begin(ctx):
    #Displaying Welcome Message
    welcome_embed = discord.Embed(
        title="WELCOME TO JOURNEY TO PARADISE",
        color=0xFFFFF0)
    
    #Image Showing Synopsis
    image_embed = discord.Embed(color=0xFFFFF0)
    image_embed.set_image(
        url=
        "https://cdn.discordapp.com/attachments/1105088160033153124/1170805808011952169/b0860dac22b408122115d5edf2166150d221ed42_2000x2000.png?ex=655a60e1&is=6547ebe1&hm=665f33fc7874c84513c06c37a517f3ecdd1e56921cf111c2b5d3de17251cc272&"
    )

    #Embed for Main Synopsis
    synopsis_embed = discord.Embed(
        title="SYNOPSIS",
        description=
        """▬▬▬▬▬▬▬▬▬▬▬▬
**Alyssum**. All that exists in the world. To you, it is reality. To you, there is nothing beyond those walls.
A grand kingdom, split between levels of class. Since you have found yourself branded a criminal for **Abyssal Selection**, you are likely from the peasantry. Being a land of limited resource and area, population control is deemed imperative. Those deemed 'undesirable', whether for criminal or societal reasons, are thrown out into the Abyss every six months. 

This is your fate,
though of course, this is a lie. There is no such 𝐚𝐛𝐲𝐬𝐬.
▬▬▬▬▬▬▬▬▬▬▬▬

Past the confines of the barrier is a vast, unconquered continent: **Elyssium**.
You are now a __Hunter__, with but three objectives.
➼ **Expand**: Widen the associations influence by gaining control of these foreign lands.
➼**Hunt**: The world beyond the barrier is a cruel one, laid barren by the presence of monsters; **Meilum**. You will learn to vanquish these beasts. Slay them. Study them. Whatever will let you-
➼ **Survive**: Death is the ultimate end. Do not fail those you left behind, but more important, do not fail yourself.

Use the .create command to continue onwards.
    """,
        color=0xFFFFF0)

    await ctx.send(embed=welcome_embed)
    await ctx.send(embed=image_embed)
    await ctx.send(embed=synopsis_embed)


# Helper function to get user input
async def get_user_input(ctx, prompt):
    # Sends the Needed Prompt
    await ctx.send(prompt)

    # Checks the message sent by the user
    def check(message):
        return message.author == ctx.author and message.channel == ctx.channel

    # Generates the return needed for the message
    response = await bot.wait_for('message',
                                  check=lambda m: m.author == ctx.author)
    return response.content


#Used in the process of character creation
@bot.command()
async def create(ctx):
    await ctx.send(
        "Welcome to the beginning of character creation. At any point in time, you can access your character\'s Hunter Profile by using the command ``.profile``, followed by the name you have given to them. You may cancel the creation process at any time by inputting the word 'cancel'. ``` ```"
    )
    count=0
    message_to_send=[
        # Name Message
        """╔⏤⏤⏤ Before being thrown into the abyss, Hunters are stricken of their family name. Your character may choose to retain theirs or choose another, but it is not uncommon to find those who simply go by their first name. Also be aware the setting is roughly based off European Culture.

        With all that being said, please enter your Hunter\'s ``name``:""",
        # Description Message
        "╔⏤⏤⏤ Now, enter a short ``description`` of your Hunter. Something that summarises them as a person, usually within a sentence or so:",
        # Appearance Message
        "╔⏤⏤⏤ Describe your Hunter's ``physical traits and appearance``. These include natural traits such as skin colour or body build, as well as clothing and/or accessories. Any notable physical trait may be described:",
        # Age Message
        "╔⏤⏤⏤ Enter your Hunter\'s ``age``. Keep in mind that nothing below the age of 13 may be chosen for the selection:",
        # Birth Date
        "╔⏤⏤⏤ Enter your Hunter\'s ``birthdate`` in the format DD/MM. Year is not needed:",
        # Height
        "╔⏤⏤⏤ Enter your character\'s ``height``, in the format of feet and inches. The average height for men is 5\'10 (178cm) and the average height for women is 5\'5 (165cm), so try and do something applicable in that range:",
        # Weight
        "╔⏤⏤⏤ Enter your character\'s ``weight``, preferably in kilograms:",
        # Personality
        "╔⏤⏤⏤ Describe your Hunter\'s ``personality and behaviour``, preferably within a paragraph or three. This could be their general personality traits, likes, dislikes, habits, fears, etc:",
        # Talents
        "╔⏤⏤⏤ Describe your Hunter\'s ``talents``, whether it be natural aptitudes or skills. As these will have an effect in roleplay, three is the maximum at start, with a maximum of one directly relating to combat:",
        # Abyssal Selection
        """╔⏤⏤⏤ To be a Hunter means you have been chosen for the ``Abyssal Selection``. This may be either applied to a persons through means of law, or by an organised vote by one\'s neighbours. Reasons include but are not limited to; committing a heinous crime, possessing \'undesirable traits\' (remember this is a Medieval-Esc Setting), or being suspected of colluding with the occult.

Regardless of the reason, you have been selected for exile. Thus, briefly describe why your character has been chosen for ``Abyssal Selection``:""",
    ]
    char_list=[]
    cancel = False
    # Check if the user has already created two profiles
    profile_keys = [key for key in db.keys() if key.startswith(f"{ctx.author.id}_char")]
    if len(profile_keys) >= 2:
        await ctx.send(
            "You have reached the ``character creation limit``! You may only create two characters. You may delete one if you would no longer like to use them using the .delete command, or boost to gain an extra slot."
        )
        return
        
    while cancel == False and count != 11:
        input=await get_user_input(
            ctx,
            message_to_send[count]
        )
        if input.lower()=="cancel":
            cancel=True
        else:
            char_list.append(input)
            count+=1
        if count==10:
            await ctx.send("╔⏤⏤⏤ Now, please upload an image of your character.")

            image_msg = await bot.wait_for(
                    'message',
                    check=lambda m: m.author == ctx.author and m.attachments)
            if image_msg=="cancel":
                cancel=True
            else:
                try:
                    image_url = image_msg.attachments[0].url
                    await ctx.send("Image uploaded successfully!")

                except:
                    await ctx.send(
                        "Invalid image. Your character will not have an associated image.")
            count += 1
    if cancel == True:
        await ctx.send("You have ``cancelled`` the creation process. Use the command .begin to start again.")
        return
    else:

        # Create a Profile for this character
        profile_key = f"{ctx.author.id}_char_{len(profile_keys) + 1}"
        user_id = str(ctx.author.id)
        db[profile_key] = {
            "name": char_list[0],
            "description": char_list[1],
            "physical_description": char_list[2],
            "age": char_list[3],
            "birthdate": char_list[4],
            "height": char_list[5],
            "weight": char_list[6],
            "personality": char_list[7],
            "talents": char_list[8],
            "reason_for_selection": char_list[9],
            "image_url": image_url,
            "user_id": user_id,
            }

        # Create an empty inventory for this character
        inventory_key = f"{profile_key}_inventory"
        db[inventory_key] = []

        # Send Final Message
        await ctx.send(
            """``` ```You have now completed the character creation process. Remember, you can always use .profile followed by your character's name to display their ``Hunter Profile`` (use speech marks if it does not work). A staff member will look over your character profile, and if everything is alright, you will be approved and gain access to the rest of the server.

Best of luck on your travels Hunter!"""
        )

        # Display their Hunter Profile
        await profile(ctx, char_list[0])

@bot.command()
@commands.has_permissions(administrator=True)
async def display_names(ctx):
    for key in db.keys():
        if key.endswith("_char_1") or key.endswith("_char_2"):
            char_data = db[key]
            await ctx.send(f"Name: {char_data['name']}")
        

# Used to display a character's Hunter Profile
@bot.command()
async def profile(ctx, char_name: str):
    profile_key = None
    for key in db.keys():
        if (key.endswith("_char_1") or key.endswith("_char_2")) and db[key]["name"] == char_name:

            profile_key = key
            break

    if profile_key:
        char_data = db[profile_key]

        # Create the first embed (Basic Information)
        basic_info_embed = discord.Embed(
            title=char_data["name"],
            description=char_data["description"],
            color=0x7289da
        )
        basic_info_embed.set_author(name="Basic Information")
        basic_info_embed.add_field(name="Physical Description", value=char_data["physical_description"])
        basic_info_embed.add_field(name="Age", value=char_data["age"], inline=True)
        basic_info_embed.add_field(name="Birthdate", value=char_data["birthdate"], inline=True)
        basic_info_embed.add_field(name="Height", value=char_data["height"], inline=True)
        basic_info_embed.add_field(name="Weight", value=char_data["weight"], inline=True)

        # Determine where to place the personality information
        talents_text = char_data["talents"]

        if len(talents_text) > 1000:
            # Create a new embed specifically for Talents
            talents_embed = discord.Embed(
                title=char_data["name"],
                description=char_data["talents"],
                    color=0x7289da
                )
            talents_embed.set_author(name="Talents")

            # Create an embed for other Personal Details
            personal_info_embed = discord.Embed(
                title=char_data["name"],
                description="**Personality** • ─┉─ ╮\n " + char_data["personality"],
                color=0x7289da
            )
            personal_info_embed.set_author(name="Personal Information")
            personal_info_embed.add_field(name="Reason for Abyssal Selection", value=char_data["reason_for_selection"])
        else:
            # Create the second embed (Personal Information)
            personal_info_embed = discord.Embed(
                title=char_data["name"],
                description="**Personality** • ─┉─ ╮\n " + char_data["personality"],
                color=0x7289da
            )
            personal_info_embed.set_author(name="Personal Information")
            personal_info_embed.add_field(name="Talents", value=char_data["talents"])
            personal_info_embed.add_field(name="Reason for Abyssal Selection", value=char_data["reason_for_selection"])

        # Create the third embed (Appearance)
        appearance_embed = discord.Embed(
            title=char_data["name"],
            color=0x7289da
        )
        appearance_embed.set_author(name="Appearance")
        appearance_embed.set_image(url=char_data.get(
            "image_url",
            "https://cdn.discordapp.com/attachments/1105088160033153124/1170558597378359396/1665px-No-Image-Placeholder.png?ex=65597aa5&is=654705a5&hm=57656f9a6f178537ad3ad2a7652f92458aa6d1fb893f30e4857248f24e5b09a5&"
        ))

        # Send the three embeds in the same channel where the command was invoked
        await ctx.send(embed=basic_info_embed)
        # Send the Personality embed if it exists
        if len(talents_text) > 1000:
            await ctx.send(embed=personal_info_embed)
            await ctx.send(embed=talents_embed)

        # Send the Personal Information embed, if Personality was not too long
        if len(talents_text) <= 1000:
            await ctx.send(embed=personal_info_embed)
            
        await ctx.send(embed=appearance_embed)
    else:
        await ctx.send(
            f"No character profile found with the name '{char_name}'. Use `.create` to start character creation."
        )

@bot.command()
@commands.has_permissions(administrator=True)
async def view_profile(ctx, user_id: int, char_name: str):
    profile_key = None
    # Iterate over all keys in the database
    for key in db.keys():
        if (key.endswith("_char_1") or key.endswith("_char_2")) and db[key]["name"] == char_name:

            profile_key = key
            break

    if profile_key:
        char_data = db[profile_key]

        # Create the first embed (Basic Information)
        basic_info_embed = discord.Embed(
            title=char_data["name"],
            description=char_data["description"],
            color=0x7289da
        )
        basic_info_embed.set_author(name="Basic Information")
        basic_info_embed.add_field(name="Physical Description", value=char_data["physical_description"])
        basic_info_embed.add_field(name="Age", value=char_data["age"], inline=True)
        basic_info_embed.add_field(name="Birthdate", value=char_data["birthdate"], inline=True)
        basic_info_embed.add_field(name="Height", value=char_data["height"], inline=True)
        basic_info_embed.add_field(name="Weight", value=char_data["weight"], inline=True)

        # Determine where to place the personality information
        talents_text = char_data["talents"]

        if len(talents_text) > 1000:
            # Create a new embed specifically for Talents
            talents_embed = discord.Embed(
                title=char_data["name"],
                description=char_data["talents"],
                    color=0x7289da
                )
            talents_embed.set_author(name="Talents")

            # Create an embed for other Personal Details
            personal_info_embed = discord.Embed(
                title=char_data["name"],
                description="**Personality** • ─┉─ ╮\n " + char_data["personality"],
                color=0x7289da
            )
            personal_info_embed.set_author(name="Personal Information")
            personal_info_embed.add_field(name="Reason for Abyssal Selection", value=char_data["reason_for_selection"])
        else:
            # Create the second embed (Personal Information)
            personal_info_embed = discord.Embed(
                title=char_data["name"],
                description="**Personality** • ─┉─ ╮\n " + char_data["personality"],
                color=0x7289da
            )
            personal_info_embed.set_author(name="Personal Information")
            personal_info_embed.add_field(name="Talents", value=char_data["talents"])
            personal_info_embed.add_field(name="Reason for Abyssal Selection", value=char_data["reason_for_selection"])

        # Create the third embed (Appearance)
        appearance_embed = discord.Embed(
            title=char_data["name"],
            color=0x7289da
        )
        appearance_embed.set_author(name="Appearance")
        appearance_embed.set_image(url=char_data.get(
            "image_url",
            "https://cdn.discordapp.com/attachments/1105088160033153124/1170558597378359396/1665px-No-Image-Placeholder.png?ex=65597aa5&is=654705a5&hm=57656f9a6f178537ad3ad2a7652f92458aa6d1fb893f30e4857248f24e5b09a5&"
        ))

        # Send the three embeds in the same channel where the command was invoked
        await ctx.send(embed=basic_info_embed)
        # Send the Personality embed if it exists
        if len(talents_text) > 1000:
            await ctx.send(embed=personal_info_embed)
            await ctx.send(embed=talents_embed)

        # Send the Personal Information embed, if Personality was not too long
        if len(talents_text) <= 1000:
            await ctx.send(embed=personal_info_embed)

        await ctx.send(embed=appearance_embed)
    else:
        await ctx.send(
            f"No character profile found with the name '{char_name}'. Use `.create` to start character creation."
        )


# Command to edit character details
@bot.command()
async def edit(ctx, char_name: str, attribute: str):
    profile_key = None
    # Locates the correct key by iterating through the array
    for key in db.keys():
        if (key.endswith("_char_1") or key.endswith("_char_2")) and db[key]["name"] == char_name:
            profile_key = key
            break

    if profile_key:
        char_data = db[profile_key]
        attribute = attribute.lower()
        
        if attribute == "image_url":
            await ctx.send(f"Here is the ``current image``: {char_data.get('image_url', 'No image')}")
            new_image_url = await get_user_input(ctx, "Enter the new image in the form of a URL(right click on the image, select copy link and paste):")
            if new_image_url:
                char_data["image_url"] = new_image_url
                db[profile_key] = char_data
                await ctx.send("``Image URL`` updated successfully.")
            else:
                await ctx.send("Invalid ``image URL``. Image URL not updated.")
        elif attribute in char_data:
            await ctx.send(f"Here is the current value of ``{attribute}``:\n {char_data[attribute]}")
            new_value = await get_user_input(ctx, f"Enter the new value for ``{attribute}``.")
            if new_value:
                char_data[attribute] = new_value
                db[profile_key] = char_data
                await ctx.send(f"``{attribute}`` has been updated successfully.")
        else:
            await ctx.send("Invalid attribute. Use `.profile` to see your character's attributes.")
    else:
        await ctx.send(f"No character profile found with the name '{char_name}'. Use ``.create`` to start character creation.")

    # List out character profiles
@bot.command()
async def list(ctx):
    user_id = str(ctx.author.id)  # Get the user's Discord ID as a string
    embed = discord.Embed(title="Hunter Profiles", color=0x7289da)

    for key in db.keys():
        if (key.endswith("_char_1") or key.endswith("_char_2")) and db[key].get("user_id") == user_id:
            char_data = db[key]
            embed.add_field(
                name=f"{char_data['name']}",
                value=char_data['description'],
                inline=False
            )

    await ctx.send(embed=embed)

# List All Hunter Profiles
@bot.command()
@commands.has_permissions(administrator=True)
async def list_all(ctx):
    embed = discord.Embed(title="All Hunter Profiles", color=0x7289da)

    for key in db.keys():
        if key.endswith("_char_1") or key.endswith("_char_2"):
            char_data = db[key]
            embed.add_field(
                name=f"{char_data['name']}",
                value=char_data['description'],
                inline=False
            )

    await ctx.send(embed=embed)
    
# Command to get user confirmation
async def get_confirmation(ctx, prompt):
    await ctx.send(prompt)
    def check(message):
        return message.author == ctx.author and message.channel == ctx.channel and message.content.lower() in ['yes', 'no']
    try:
        response = await bot.wait_for('message', check=check, timeout=30)
        return response.content.lower() == 'yes'
    except asyncio.TimeoutError:
        await ctx.send("You took too long to respond. ``Character deletion`` process has been canceled.")
        return False

# Command to delete character profile
@bot.command()
async def delete(ctx, char_name: str):
    profile_key = None
    for key in db.keys():
        if (key.endswith("_char_1") or key.endswith("_char_2")) and db[key]["name"] == char_name:
            profile_key = key
            break

    if profile_key:
        confirmation = await get_confirmation(ctx, f"Are you sure you want to ``delete`` the character profile '{char_name}'? Type 'yes' to confirm or 'no' to cancel.")
        if confirmation:
            del db[profile_key]
            await ctx.send(f"Character profile '{char_name}' has been ``deleted successfully``.")
        else:
            await ctx.send(f"Character profile '{char_name}' ``deletion canceled``.")
    else:
        await ctx.send(f"No character profile found with the name '{char_name}'. Use `.create` to start character creation.")

# Command Handling Inventory Options
@bot.command()
@commands.has_permissions(administrator=True)
async def inventory_staff(ctx, action):
    # Add Action
    if action.lower() == "add":
        char_name = await get_user_input(ctx, "╔⏤⏤⏤ Enter the ``name`` of the character you are adding an item to:")
        if not char_name:
            return

        profile_key = None
        for key in db.keys():
            if (key.endswith("_char_1") or key.endswith("_char_2")) and db[key]["name"] == char_name:
                profile_key = key
                break

        if not profile_key:
            await ctx.send(f"No character profile found with the name '{char_name}'. Use `.create` to start character creation.")
            return

        item_name = await get_user_input(ctx, "╔⏤⏤⏤ Enter the ``name of the item`` you are adding:")
        if not item_name:
            return

        item_sdesc = await get_user_input(ctx, "╔⏤⏤⏤ Enter a brief ``description`` of the item you are adding that summarises its nature and effects:")
        if not item_sdesc:
            return

        item_ldesc = await get_user_input(ctx, "╔⏤⏤⏤ Enter a ``long description`` of the item you are adding, that goes over its intracasies and more minute details:")
        if not item_ldesc:
            return

        item_image = await get_user_input(ctx, "╔⏤⏤⏤ Enter the ``image_URL`` of the item to serve as its appearance (right click on an image, then copy link):")
        if not item_image:
            return

        # Create a unique item key using a counter
        counter_key = f"{profile_key}_item_counter"
        item_counter = db.get(counter_key, 0) + 1
        db[counter_key] = item_counter
        item_key = f"{profile_key}_item_{item_counter}"

        # Save the item details in its unique key
        db[item_key] = {
            "name": item_name,
            "sdescription": item_sdesc,
            "ldescription": item_ldesc,
            "image": item_image,
        }

        # Update the character's inventory list
        inventory_key = f"{profile_key}_inventory"
        inventory = db.get(inventory_key, [])
        inventory.append({"name": item_name, "sdescription": item_sdesc})
        db[inventory_key] = inventory

        await ctx.send(f"Item ``{item_name}`` added to {char_name}'s inventory successfully!")

    # Remove Action
    elif action.lower() == "remove":
        char_name = await get_user_input(ctx, "╔⏤⏤⏤ Enter the character ``name``:")
        if not char_name:
            return

        item_name = await get_user_input(ctx, "╔⏤⏤⏤ Enter the ``item name`` to be removed:")
        if not item_name:
            return

        profile_key = None
        for key in db.keys():
            if (key.endswith("_char_1") or key.endswith("_char_2")) and db[key]["name"] == char_name:
                profile_key = key
                break

        if not profile_key:
            await ctx.send(f"No character profile found with the name {char_name}.")
            return

        # Remove the item from the character's inventory list
        inventory_key = f"{profile_key}_inventory"
        inventory = db.get(inventory_key, [])
        inventory = [item for item in inventory if item["name"] != item_name]
        db[inventory_key] = inventory

        # Find and delete the unique item key
        item_key = None
        for key in db.keys():
            if key.startswith(f"{profile_key}_item_") and db[key]["name"] == item_name:
                item_key = key
                break

        if item_key:
            del db[item_key]
            await ctx.send(f"Item ``{item_name}`` removed from {char_name}'s inventory successfully!")
        else:
            await ctx.send(f"No item named ``{item_name}`` found in {char_name}'s inventory.")
     
@bot.command()
async def inventory(ctx, action):
    # Show Inventory Action
    if action.lower() == "show_inventory":
        char_name = await get_user_input(ctx, "╔⏤⏤⏤ Enter the ``name`` of the character whose inventory you want to view:")
        if not char_name:
            return

        profile_key = None
        for key in db.keys():
            if (key.endswith("_char_1") or key.endswith("_char_2")) and db[key]["name"] == char_name:
                profile_key = key
                break

        if not profile_key:
            await ctx.send(f"No character profile found with the name {char_name}.")
            return

        inventory_key = f"{profile_key}_inventory"
        inventory = db.get(inventory_key, [])

        if not inventory:
            await ctx.send(f"{char_name} has no items in their inventory.")
            return

        embed = discord.Embed(title=f"{char_name}'s Inventory", color=0x7289da)
        for item in inventory:
            embed.add_field(name=item["name"], value=item["sdescription"], inline=False)

        await ctx.send(embed=embed)

    # Show Item Action
    elif action.lower() == "show_item":
        char_name = await get_user_input(ctx, "╔⏤⏤⏤ Enter the ``name`` of the character whose item you want to view:")
        if not char_name:
            return

        item_name = await get_user_input(ctx, "╔⏤⏤⏤ Enter the ``name of the item`` you want to view:")
        if not item_name:
            return

        profile_key = None
        for key in db.keys():
            if (key.endswith("_char_1") or key.endswith("_char_2")) and db[key]["name"] == char_name:
                profile_key = key
                break

        if not profile_key:
            await ctx.send(f"No character profile found with the name {char_name}.")
            return

        item_key = None
        for key in db.keys():
            if key.startswith(f"{profile_key}_item_") and db[key]["name"] == item_name:
                item_key = key
                break

        if not item_key:
            await ctx.send(f"No item named '{item_name}' found in {char_name}'s inventory.")
            return

        item = db[item_key]
        embed = discord.Embed(title=item["name"], description=item["sdescription"], color=0x7289da)
        embed.set_image(url=item["image"])
        embed.add_field(name="Full Description", value=item["ldescription"], inline=False)

        await ctx.send(embed=embed)
    

# Debugging Tools
# Print All Keys
@bot.command()
async def print_keys(ctx):
    keys = db.keys()
    keys_list = '\n'.join(keys) if keys else "No keys found in the database."

    await ctx.send(f"Database Keys:\n{keys_list}")

# Delete All Keys
@bot.command()
@commands.has_permissions(administrator=True)
async def delete_all_keys(ctx):
    keys = db.keys()  # db.keys() should not be awaited

    if not keys:
        await ctx.send("No keys found in the database to delete.")
        return

    for key in keys:
        del db[key]  # Deleting keys directly

    await ctx.send("All keys have been successfully deleted from the database.")

try:
    bot.run(os.environ['Token'])
except discord.HTTPException as e:
    if e.status == 429:
        print(
            "The discord servers denied the connection for making too many requests"
        )
        print(
            "Get help from https://stackoverflow.com/questions/66724687/in-discord-py-how-to-solve-the-error-for-toomanyrequests"
        )
    else:
        raise e
