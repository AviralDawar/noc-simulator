class ProcessingElement():

    # Constructs a ProcessingElement with a given id
    # id - unique identifier of the pe
    #
    # Also set:
    #   out_port    = None
    #   flit_buffer = []
    # - out_port will be later used to store a reference to
    #   the local port on the router.
    # - flit_buffer stores a list of tuples (cycle number, Flit object)
    #   sorted by their cycle number
    def __init__(self, id):
        raise NotImplementedError
    
    # if the cycle number matches the head of the flit_buffer
    # pop out the tuple and insert the flit into the out_port
    # buffer(refer buffer.py for function call to insert)
    def run(self, simulator_context):
        raise NotImplementedError
