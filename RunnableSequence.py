from langchain.schema.runnable import RunnableLambda, RunnableSequence

# Step 1: double the number
Double = RunnableLambda(lambda x: x * 2)

# Step 2: square the number
Square = RunnableLambda(lambda x: x * x)

# Step 3: convert to string with label
ToString = RunnableLambda(lambda x: f"Final result is {x}")

# Create a RunnableSequence (Double → Square → ToString)
pipeline = RunnableSequence(first=Double, middle=[Square], last=ToString)

# Run it
print(pipeline.invoke(3))  
# Process:
#   3 → Double → 6
#   6 → Square → 36
#   36 → ToString → "Final result is 36"
