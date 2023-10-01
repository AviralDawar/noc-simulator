def Buffer():

    # Set:
    # 	commited_buffer = []
    # uncommited_buffer = []
    def __init__(self):
        raise NotImplementedError

    # flit is a required argument.
    # Push a flit into the uncommited_buffer.
    def push(self, flit):
        raise NotImplementedError

    # Pop and return the flit at the start of the commited_buffer
    # if the buffer is empty return None
    def pop(self):
        raise NotImplementedError
    
    # Return the flit at the start of the commited_buffer do not
    # pop it from the buffer.
    # If the buffer is empty return None
    def peek(self):
        raise NotImplementedError

    # Move a single flit from the uncommited_buffer
    # to the commited_buffer. If no flit is available
    # do nothing.
    # 
    # When moving a flit print the flit's details. This will
    # be later replaced with file logging
    def run(simulator_context):
        raise NotImplementedError
