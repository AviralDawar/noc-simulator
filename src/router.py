class Router():
    # Set:
    #   cross_bar        = CrossBar()
    #   switch_allocator = SwitchAllocator()
    def __init__(self):
        raise NotImplementedError

    # since it is pipelined all units will run in the same clock cycle
    # units are executed in reverse order since previous units edit
    # the state of the next unit which we need to for correct functioning
    def run(self, simulator_context):
        self.cross_bar.run(simulator_context)
        self.switch_allocator.run(simulator_context, self.cross_bar)
        for buffer in self.cross_bar.input_buffers:
            buffer.run(simulator_context)