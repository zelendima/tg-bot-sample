from aiogram import Router, types, F

from database.models import User
from database.orm_query import orm_add_object, orm_get_user
from filters.chat_types import IsAdmin
from sqlalchemy.ext.asyncio import AsyncSession


admin_router = Router()
admin_router.message.filter(IsAdmin())
admin_router.callback_query.filter(IsAdmin())


@admin_router.message(F.text == "/start")
async def start_command(message: types.Message, session: AsyncSession):
    user_id = message.from_user.id
    user = await orm_get_user(user_id=user_id, session=session)
    if not user:
        user = User(user_id=user_id)
        await orm_add_object(obj=user, session=session)

    await message.reply(f"Приветствую в боте, админ: {message.from_user.first_name}")


# Обработка всех сообщений от админов
@admin_router.message()
async def handle_admin_message(message: types.Message):
    await message.reply(f"Cообщение от администратора: {message.text}")


# Обработка всех колбеков от админов
@admin_router.callback_query()
async def handle_admin_callback(callback: types.CallbackQuery):
    await callback.answer("Колбек получен от администратора", show_alert=True)