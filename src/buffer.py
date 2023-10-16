class Buffer():

    # Set:
    # 	commited_buffer = []
    # uncommited_buffer = []
    def __init__(self):
        self.committed_buffer = []
        self.uncommitted_buffer = []

    # flit is a required argument.
    # Push a flit into the uncommited_buffer.
    def push(self, flit):
        self.uncommitted_buffer.append(flit)

    # Pop and return the flit at the start of the commited_buffer
    # if the buffer is empty return None
    def pop(self):
        if len(self.committed_buffer) == 0:
            return None
        return self.committed_buffer.pop(0)
    
    # Return the flit at the start of the commited_buffer do not
    # pop it from the buffer.
    # If the buffer is empty return None
    def peek(self):
        if len(self.committed_buffer) == 0:
            return None
        return self.committed_buffer[0]


    # Move a single flit from the uncommited_buffer
    # to the commited_buffer. If no flit is available
    # do nothing.
    # 
    # When moving a flit print the flit's details. This will
    # be later replaced with file logging
    def run(self):
        if len(self.uncommitted_buffer) == 0:
            return
        flit = self.uncommitted_buffer.pop(0)
        self.committed_buffer.append(flit)

        #Should print or return?
        print(f"Flit moved from uncommitted to committed buffer: {flit}")



# Testing the Buffer Class
'''
buffer = Buffer()
# Push some flits into the uncommitted buffer
buffer.push("Flit1")
buffer.push("Flit2")
buffer.push("Flit3")

# Run the buffer method to move a flit
buffer.run()

# Peek into the committed buffer
print(f"Peek into committed buffer: {buffer.peek()}")

# Pop a flit from the committed buffer
popped_flit = buffer.pop()
print(f"Popped flit from committed buffer: {popped_flit}")

# Peek again to see the change
print(f"Peek into committed buffer after pop: {buffer.peek()}")

# Move another flit and then peek
buffer.run()
print(f"Peek into committed buffer after second run: {buffer.peek()}")
'''