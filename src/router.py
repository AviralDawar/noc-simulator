from cross_bar import CrossBar
from switch_allocator import SwitchAllocator
from processing_element import ProcessingElement


class Router():
    def __init__(self, id, buffer_delay, sa_delay, xbar_delay, sim_mode):
        self.cross_bar = CrossBar(buffer_delay, xbar_delay, sim_mode)
        self.switch_allocator = SwitchAllocator(sa_delay, sim_mode)
        self.id = int(id)
        self.processing_element = ProcessingElement(id)
        self.last_run_cycle = 0

        self.max_delay = max(self.cross_bar.delay, self.switch_allocator.delay)
        for _, buffer in self.cross_bar.input_buffers.items():
            self.max_delay = max(self.max_delay, buffer.delay)

        print(f"Router {id} received delay {self.max_delay}")

    def run(self, simulator_context):
        if simulator_context['sim_mode'] == 'PVS':
            if (simulator_context["cycle_number"] - self.last_run_cycle) < self.max_delay:
                return
            else:
                self.last_run_cycle = simulator_context["cycle_number"]

        self.cross_bar.run(simulator_context, self.id)
        self.switch_allocator.run(simulator_context, self.cross_bar, self.id)
        for buffer_name, buffer in self.cross_bar.input_buffers.items():
            buffer.run(simulator_context, self.id, buffer_name)
