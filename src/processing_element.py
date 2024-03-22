from buffer import Buffer
 
class ProcessingElement():
    def __init__(self, id):
        self.id = id
        self.out_port = None
        self.input_buffer = Buffer(0, "")
        self.flit_buffer = []

    def run(self, simulator_context):
        if len(self.input_buffer.uncommitted_buffer) > 0:
            flit = self.input_buffer.uncommitted_buffer.pop(0)
            prev_key = flit.curr_unit
            curr_key = f"pe-{self.id}"
            link_key = ""
            if prev_key < curr_key:
                link_key = prev_key +"---"+curr_key
            else:
                link_key = curr_key +"---"+ prev_key

            simulator_context['flit_travel_record'][link_key] += 1

            flit.latency = (simulator_context['cycle_number'] - flit.insertion_cycle) * simulator_context['cycle_delay']
            simulator_context["logger"].log(
                f"Processing element {self.id} received {flit} @{simulator_context['cycle_number']}")
            simulator_context["logger"].report(
                f"Buffer | ProcessingElement: {self.id} | {flit} | Delay: {flit.latency}")
            simulator_context["arrived_flit_buffer"].append(flit)

        if self.out_port is None:
            raise Exception(
                f"Out port for processing element {self.id} not set")

        has_multiple = False
        multiple_flit_cycles = set()
        while len(self.flit_buffer) > 0 and self.flit_buffer[0][0] < simulator_context["cycle_number"]:
            has_multiple = True
            multiple_flit_cycles.add(self.flit_buffer.pop(0)[0])
        
        if has_multiple:
            simulator_context["logger"].log(
                f"Processing element {self.id} has multiple flits for cycle numbers: {multiple_flit_cycles}")
            simulator_context["logger"].log(
                f"Excess flits dropped!")

        if len(self.flit_buffer) > 0 and self.flit_buffer[0][0] == simulator_context["cycle_number"]:
            _, flit = self.flit_buffer.pop(0)
            self.out_port.push(flit)
            simulator_context["logger"].log(
                f"Processing element {self.id} pushing {flit} @{simulator_context['cycle_number']}")
            simulator_context["was_idle"] = False
