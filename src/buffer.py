class Buffer():
    def __init__(self):
        self.committed_buffer = []
        self.ready_buffer = []
        self.uncommitted_buffer = []

    def push(self, flit):
        self.uncommitted_buffer.append(flit)

    def pop(self):
        if len(self.committed_buffer) == 0:
            return None
        return self.committed_buffer.pop(0)

    def peek(self):
        if len(self.committed_buffer) == 0:
            return None
        return self.committed_buffer[0]

    def run(self, simulator_context, router_id, input_buffer_name):
        if len(self.ready_buffer) > 0:
            flit = self.ready_buffer.pop(0)
            self.committed_buffer.append(flit)
            simulator_context["logger"].log(
                f"Buffer in router {router_id}, input buffer name {input_buffer_name} readied {flit} @{simulator_context['cycle_number']}")
        if len(self.uncommitted_buffer) > 0:
            flit = self.uncommitted_buffer.pop(0)
            self.ready_buffer.append(flit)
