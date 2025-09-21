from langchain.schema.runnable import RunnableLambda, RunnableParallel

# Step 1: double the number
Double = RunnableLambda(lambda x: x * 2)

# Step 2: square the number
Square = RunnableLambda(lambda x: x * x)

# Step 3: increment the number
Increment = RunnableLambda(lambda x: x + 1)

# Run all three in parallel
ParallelStep = RunnableParallel([Double, Square, Increment])

# Run it
print(ParallelStep.invoke(3))
# Output:
# [6, 9, 4]
