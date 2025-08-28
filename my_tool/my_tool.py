from agents import function_tool, RunContextWrapper
from user_data_type_schema.user_data import UserDataType


@function_tool
def get_age(ctx: RunContextWrapper[UserDataType]):
    """age function"""
    print("Age tool --->")
    # print("ctx--->",ctx.context["name"])
    return f"Your age is {ctx.context.age}."