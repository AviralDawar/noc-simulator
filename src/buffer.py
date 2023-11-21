import numpy as np

class Buffer():
    def __init__(self, delay, sim_mode):
        if sim_mode == 'PVA':
            self.delay = delay
        else:
            sigma = delay * 0.1
            self.delay = np.clip(np.random.normal(
                delay, sigma), delay - 3 * sigma, delay + 3 * sigma)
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
            simulator_context["logger"].report(
                f"Buffer: {input_buffer_name} | Router: {router_id} | {flit} | Delay: {(simulator_context['cycle_number'] - flit.insertion_cycle) * simulator_context['cycle_delay']}")
            simulator_context["was_idle"] = False
        if len(self.uncommitted_buffer) > 0:
            flit = self.uncommitted_buffer.pop(0)
            self.ready_buffer.append(flit)

            prev_key = flit.curr_unit
            curr_key = f"r-{router_id}"
            link_key = ""
            if prev_key < curr_key:
                link_key = prev_key +"---"+curr_key
            else:
                link_key = curr_key +"---"+ prev_key
            flit.curr_unit = curr_key
            simulator_context['flit_travel_record'][link_key] += 1
            simulator_context["was_idle"] = False
