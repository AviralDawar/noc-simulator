from buffer import Buffer
from collections import defaultdict
import numpy as np

class StatefulBool():
    def __init__(self, value=False):
        self.curr = value
        self.fut = value

    def __bool__(self):
        return self.curr

    def update(self):
        self.curr = self.fut

    def set(self, value):
        self.fut = value

    def imm_set(self, value):
        self.curr = value
        self.fut = value


class CrossBar():
    def __init__(self, buffer_delay, delay, sim_mode):
        if sim_mode == 'PVA':
            self.delay = delay
        else:
            sigma = delay * 0.1
            self.delay = np.clip(np.random.normal(
                delay, sigma), delay - 3 * sigma, delay + 3 * sigma)

        self.flits_sent = defaultdict(int)
        self.out_ports = {
            "north": None,
            "south": None,
            "west": None,
            "east": None,
            "pe": None
        }
        self.connections = {
            "north": None,
            "south": None,
            "west": None,
            "east": None,
            "pe": None
        }
        self.port_in_use = {
            "north": StatefulBool(),
            "south": StatefulBool(),
            "west": StatefulBool(),
            "east": StatefulBool(),
            "pe": StatefulBool()
        }
        self.input_buffers = {
            "north": Buffer(buffer_delay, sim_mode),
            "south": Buffer(buffer_delay, sim_mode),
            "west": Buffer(buffer_delay, sim_mode),
            "east": Buffer(buffer_delay, sim_mode),
            "pe": Buffer(buffer_delay, sim_mode)
        }

    def run(self, simulator_context, router_id):
        for buffer_name, out_port_name in self.connections.items():
            if out_port_name is None:
                continue
            if self.port_in_use[out_port_name] and self.input_buffers[buffer_name].peek() is not None:
                flit = self.input_buffers[buffer_name].pop()
                self.out_ports[out_port_name].push(flit)
                simulator_context["logger"].log(
                    f"Cross bar in router {router_id} pushed {flit} from input buffer {buffer_name} to out port {out_port_name} @{simulator_context['cycle_number']}")
                simulator_context["logger"].report(
                    f"CrossBar | Router: {router_id} | {flit} | Delay: {(simulator_context['cycle_number'] - flit.insertion_cycle) * simulator_context['cycle_delay']}")
                simulator_context["was_idle"] = False
