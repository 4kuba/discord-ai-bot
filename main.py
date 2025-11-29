import discord
from discord.ext import commands
import os
#from rembg import remove
import numpy as np


intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
     print(f'Zalogowano jako {bot.user.name}')

@bot.command()
async def ping(ctx):
     await ctx.send(f'{round(bot.latency * 1000)} ms')
from model import get_class
@bot.command()
async def check(ctx):
     if ctx.message.attachments:
          for attachment in ctx.message.attachments:
               file_name = attachment.filename
               file_url = attachment.url
               await attachment.save((f'./images/{attachment.filename}'))
               await ctx.send(f'Zapisano plik {attachment.filename} do folderu images')
               await ctx.send(get_class(model_path='./keras_model.h5', labels_path='labels.txt', image_path=f'./images/{attachment.filename}'))
     else:
          await ctx.send('Nie ma załącznika')

@bot. command ()
async def get_img(ctx, index: int):
     img_url = os.listdir('images') [index]
     with open(f'images/{img_url}', 'rb') as f:
          picture = discord. File(f)
          await ctx.send(file=picture)

#@bot.command()
#async def rm_bg(ctx):
#     if ctx.message.attachments:
#          for attachment in ctx.message.attachments:
#               file_name = attachment.filename
#               input_path = f'./images/{file_name}'
#               output_path = f'./images/no_bg_{file_name}'
#               await attachment.save(input_path)
#               with open(input_path, 'rb') as i:
#                    input_image = i.read()
#                    output_image = remove(input_image)
#                    with open(output_path, 'wb') as o:
#                         o.write(output_image)
#               await ctx.send(file=discord.File(output_path))
#               os.remove(input_path)
#               os.remove(output_path)
#     else:
#          await ctx.send('Nie ma załącznika')

from transformers import pipeline
generator = pipeline ('text-generation', model='distilgpt2')

async def get_model_response(pytanie):
     prompt = f'Odpowiedź na pytanie: {pytanie}'
     try:
          response = generator(prompt, max_lenght=50, num_return_sequences=1)
          odpowiedz = response[0]['generated_text']

          if 'Odpowiedź na pytanie:' in odpowiedz:
               odpowiedz = odpowiedz.split('Odpowiedź na pytamie:')[-1].strip()
          return odpowiedz if odpowiedz else "Nie udało się uzyskać odpowiedzi"
     except Exception as e:
          return f'Wystąpił błąd: {e}'
@bot.command()
async def gpt(ctx, *, pytanie):
     odpowiedź = await get_model_response(pytanie)
     await ctx.send(odpowiedź)

bot.run('!put token here!')