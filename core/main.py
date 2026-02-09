import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from config import TOKEN
from game import RussianRoulette

bot = Bot(token=TOKEN)
dp = Dispatcher()
game = RussianRoulette()

# Глобальная переменная для отслеживания времени последнего хода
last_move_id = 0

@dp.message(Command("start"))
async def start_game(message: types.Message):
    game.reset()
    player = game.get_current_player()
    await message.answer(
        f"🎮 Игра началась!\nИгроки: {game.players[0]} и {game.players[1]}\n\n"
        f"Первым ходит **{player}**.\nУ тебя есть 5 секунд на кнопку /shot!"
    )
    asyncio.create_task(timer_countdown(message, game.current_step))

@dp.message(Command("shot"))
async def shot_handler(message: types.Message):
    global last_move_id
    if not game.is_active:
        return await message.answer("Игра не запущена. Нажми /start")

    player = game.get_current_player()
    last_move_id += 1 # Сбрасываем таймер для текущего хода
    
    if game.pull_trigger():
        await message.answer(f"💥 БАБАХ! {player} проиграл!")
        game.is_active = False
    else:
        game.switch_player()
        next_player = game.get_current_player()
        await message.answer(f"✅ {player} выжил! Очередь {next_player}. Поторапливайся (5 сек)!")
        asyncio.create_task(timer_countdown(message, game.current_step))

async def timer_countdown(message: types.Message, step_at_start):
    global last_move_id
    current_move = last_move_id
    
    await asyncio.sleep(5)
    
    # Если за 5 секунд номер хода не изменился и игра еще идет
    if last_move_id == current_move and game.is_active:
        loser = game.get_current_player()
        game.is_active = False
        await message.answer(f"⏰ ВРЕМЯ ВЫШЛО! {loser} струсил и проиграл!")

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())