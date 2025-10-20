from aiogram import Router, types, F

from database.models import User
from database.orm_query import orm_get_user, orm_add_object
from sqlalchemy.ext.asyncio import AsyncSession

from kbrds.inline import get_callback_btns
from kbrds.reply import main_markup

user_router = Router()


@user_router.message(F.text == "/start")
async def start_command(message: types.Message, session: AsyncSession):
    user_id = message.from_user.id
    user = await orm_get_user(user_id=user_id, session=session)
    if not user:
        user = User(user_id=user_id)
        await orm_add_object(obj=user, session=session)

    kbrd = main_markup

    await message.reply(f"Приветствую в боте: {message.from_user.first_name}", reply_markup=kbrd)


# Обработка всех сообщений от обычных пользователей
@user_router.message()
async def handle_user_message(message: types.Message):
    kbrd = get_callback_btns(btns={
        'Приветик': 'hello'
    })
    await message.reply(f"Cообщение от пользователя: {message.text}", reply_markup=kbrd)


# Обработка всех колбеков от обычных пользователей
@user_router.callback_query()
async def handle_user_callback(callback: types.CallbackQuery):
    await callback.answer("Колбек получен от пользователя", show_alert=True)