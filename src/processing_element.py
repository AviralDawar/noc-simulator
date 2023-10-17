from buffer import Buffer


class ProcessingElement():
    def __init__(self, id):
        self.id = id
        self.out_port = None
        self.input_buffer = Buffer()
        self.flit_buffer = []

    def run(self, simulator_context):
        if len(self.input_buffer.uncommitted_buffer) > 0:
            flit = self.input_buffer.uncommitted_buffer.pop(0)
            simulator_context["logger"].log(
                f"Processing element {self.id} received {flit} @{simulator_context['cycle_number']}")
            simulator_context["logger"].report(
                f"Buffer | ProcessingElement: {self.id} | {flit} | Delay: {(simulator_context['cycle_number'] - flit.insertion_cycle) * simulator_context['cycle_delay']}")
        if self.out_port is None:
            raise Exception(
                f"Out port for processing element {self.id} not set")
        if len(self.flit_buffer) > 0 and self.flit_buffer[0][0] == simulator_context["cycle_number"]:
            _, flit = self.flit_buffer.pop(0)
            self.out_port.push(flit)
            simulator_context["logger"].log(
                f"Processing element {self.id} pushing {flit} @{simulator_context['cycle_number']}")
