import asyncio
from aiogram import Router, types
from aiogram.filters import Command
from core.roulette import RussianRouletteGame

class BotHandlers:
    def __init__(self, bot):
        self.router = Router()
        self.bot = bot
        self.roulette_games = {} 
        self.register_handlers()

    def register_handlers(self):
        self.router.message.register(self.start_command, Command("start"))
        self.router.message.register(self.start_roulette, Command("roulette"))
        self.router.message.register(self.shoot_roulette, Command("shoot"))

    async def start_command(self, message: types.Message):
        await message.answer("Привет! Нажми /roulette чтобы начать дуэль.")

    async def start_roulette(self, message: types.Message):
        chat_id = message.chat.id
        game = RussianRouletteGame()
        self.roulette_games[chat_id] = game

        player = game.get_current_player()
        await message.answer(
            f"🔫 Дуэль началась!\n"
            f"Игроки: {game.players[0]} vs {game.players[1]}\n"
            f"Первым стреляет: **{player}**\n"
            f"⚠️ У вас есть 5 секунд на выстрел (/shoot)!"
        )
        asyncio.create_task(self.start_timer(chat_id, game.current_index))

    async def shoot_roulette(self, message: types.Message):
        chat_id = message.chat.id
        game = self.roulette_games.get(chat_id)

        if not game or not game.is_active:
            await message.answer("Игра не начата. Введи /roulette")
            return

        current_player = game.get_current_player()
        result = game.shoot()

        if result == "click":
            next_player = game.get_current_player()
            await message.answer(f"😅 {current_player} выжил! Очередь игрока: **{next_player}**")
            asyncio.create_task(self.start_timer(chat_id, game.current_index))
        else:
            await message.answer(f"💥 БУМ! {current_player} погиб. Игра окончена.")
            if chat_id in self.roulette_games:
                del self.roulette_games[chat_id]

    async def start_timer(self, chat_id, index_at_start):
        await asyncio.sleep(5) 
        
        game = self.roulette_games.get(chat_id)
        if game and game.is_active and game.current_index == index_at_start:
            loser = game.get_current_player()
            game.is_active = False
            await self.bot.send_message(chat_id, f"⏰ Время вышло! {loser} испугался и проиграл!")
            if chat_id in self.roulette_games:
                del self.roulette_games[chat_id]