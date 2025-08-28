# how context management works on openai agent sdk

from agents import Runner, set_tracing_disabled
from my_agent.teacher_agent import assistant
from user_data_type_schema.user_data import UserDataType

set_tracing_disabled(True)

user1 = UserDataType(name="Rayyan", age=20, role="Student")

result = Runner.run_sync(
    starting_agent=assistant,
    input="what is the age of the user.",
    # input="hello",
    context=user1
    # context={"name": "Bilal", "age": 40, "role": "teacher"}
    # context=["Sir Bilal", "Sir Aneeq "]
    # context="Sir Bilal"
)

print(result.final_output)











# from agents import Runner, set_tracing_disabled, RunConfig
# from my_agent.teacher_agent import assistant
# # from my_config.gemini_config import GEMINI_MODEL, gemini_client, agent


# set_tracing_disabled(True)

# result = Runner.run_sync(
#     # starting_agent=gemini_agent, (1st step)
#     starting_agent=assistant,
#     input="hello",
#     # input="10+5=?.",
#     # input="what are the fundamentals of enlgish",
#     # input="2 + 2 =? multiply the answer with 10 whatever the answer subtract 10 from that"
#     max_turns=4
# )

# print(f"Agent name: {result.last_agent.name}")
# print(result.final_output)