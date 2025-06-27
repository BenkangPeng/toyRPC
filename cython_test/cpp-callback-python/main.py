import callback

def my_python_func(input_str: str) -> str:
    print(f"Python Process: {input_str}")
    return input_str.upper()

handler = callback.PyCallbackHandler(my_python_func)
result = handler.process("Hello, World!")
print(f"Result: {result}")