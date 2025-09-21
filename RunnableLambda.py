from langchain.schema.runnable import RunnableLambda

# Define a normal Python function
def square_number(x: int) -> int:
    return x * x

# Wrap it as RunnableLambda
Square = RunnableLambda(square_number)

# Run it
print(Square.invoke(5))  # 👉 Output: 25
