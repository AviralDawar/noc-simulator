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
        self.id = id
        self.out_port = None
        self.flit_buffer = []
    
    
    # if the cycle number matches the head of the flit_buffer
    # pop out the tuple and insert the flit into the out_port
    # buffer(refer buffer.py for function call to insert)

    def run(self, simulator_context):
        if len(self.flit_buffer)>0 and self.flit_buffer[0][0]==simulator_context.cycle:
            flit = self.flit_buffer.pop(0)
            self.out_port.push(self, flit)
