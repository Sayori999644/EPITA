from discord import app_commands, Intents, Client

TOKEN = 'MTU4MTI4MjgzOTgzNDY1Njc4MQ.GZ5cqe.cIExwS0KCQIhSwLpp6xcDlcjT4ZJTHQ7vwjZMw'

intents = Intents.default()

client = Client(intents = intents)

intents.message_content = True

tree = app_commands.CommandTree(client)

@client.event
async def on_ready():
     print('Test')


@client.event
async def on_message(message):
    if message.content == 'ping':
        await message.channel.send('pong')

@tree.command(name = 'plus', description = 'simple addition')
async def addition_cmd(ctx,a:int,b:int):
    await ctx.response.send_message(f'The calculation result is:\n{a+b}')  


client.run(TOKEN)
