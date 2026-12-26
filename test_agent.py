from assistant.agent import choose_action, execute_action

user_request = "Add practice DSA to my tasks"

decision = choose_action(user_request)

print("AI Decision:", decision)

result = execute_action(decision)

print("Execution Result:", result)