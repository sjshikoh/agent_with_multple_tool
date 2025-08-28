from agents import Agent
from my_config.gemini_config import GEMINI_MODEL
from my_tool.my_tool import get_age
from instruction.dynamic_instruction import dynamic_instruction
from user_data_type_schema.user_data import UserDataType


assistant = Agent[UserDataType](
    name="Assistant",
    instructions=dynamic_instruction,
    model=GEMINI_MODEL,
    tools=[get_age]
)












# from agents import Agent
# from my_config.gemini_config import GEMINI_MODEL
# from my_tool.math_tool import plus
# from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX


# math = Agent(
#     name="Math Teacher",
#     instructions=f"""{RECOMMENDED_PROMPT_PREFIX}
#     you are a helpful math teacher.
#     """,
#     model=GEMINI_MODEL,
#     tools=[plus],
#     handoff_description="This is a math teacher." 
# )

# english = Agent(
#     name="English Teacher",
#     instructions=f"""{RECOMMENDED_PROMPT_PREFIX}
#     you are a helpful english teacher.
#     """,
#     model=GEMINI_MODEL,
#     tools=[plus], 
#     handoff_description="This is an english teacher."
# )

# assistant = Agent(
#     name="Assistant",
#     instructions="you are a helpful assistant.",
#     model=GEMINI_MODEL,
#     handoffs=[math, english] 
# )



# # for ag in assistant.handoffs:
# #     print(f"{ag.name}: {ag.instructions}")












# # tool use behaviour
# from agents import Agent, ModelSettings
# from agents.agent import StopAtTools
# from my_config.gemini_config import GEMINI_MODEL
# from my_tool.math_tool import plus, multiply, subtract


# gemini_agent = Agent(
#     name="Sir Bilal",
#     instructions="You are a helpful math teacher.",
#     model=GEMINI_MODEL,
#     tools=[plus, multiply, subtract],
#     tool_use_behavior=StopAtTools(stop_at_tool_names=["plus", "multiply"]),
#     # tool_use_behavior="run_llm_again"
#     model_settings=ModelSettings(
#         tool_choice="subtract", parallel_tool_calls=False), #tool_choice="auto" or "none" or "required"
#         reset_tool_choice=True
# )







# code for agent as tool---->
# from agents import Agent
# from my_config.gemini_config import GEMINI_MODEL
# from my_tool.math_tool import plus, multiply, subtract
# # from my_tool.user_data import fetch_user_data import fetch_user_data, fetch_user_data_by_id

# gemini_agent = Agent(
#     name="Sir Bilal",
#     instructions="You are a helpful math teacher.",
#     model=GEMINI_MODEL,
#     tools=[plus, multiply, subtract] 
# )


# agent = Agent(
#     name="Sir Aneeq",
#     instructions="You are a helpful assistant.",
#     model=GEMINI_MODEL,
#     tools=[gemini_agent.as_tool(
#         tool_name="math_teacher", 
#         tool_description="This is a math teacher tool")] 
# )
# print(agent.tools) (step 3)

# print(gemini_agent.name)