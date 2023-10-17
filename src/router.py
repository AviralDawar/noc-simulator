from cross_bar import CrossBar
from switch_allocator import SwitchAllocator


class Router():
    def __init__(self, id):
        self.cross_bar = CrossBar()
        self.switch_allocator = SwitchAllocator()
        self.id = int(id)

    def run(self, simulator_context):
        self.cross_bar.run(simulator_context, self.id)
        self.switch_allocator.run(simulator_context, self.cross_bar, self.id)
        for buffer_name, buffer in self.cross_bar.input_buffers.items():
            buffer.run(simulator_context, self.id, buffer_name)
