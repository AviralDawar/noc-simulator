from cross_bar import CrossBar
from switch_allocator import SwitchAllocator
from processing_element import ProcessingElement

class Router():
    def __init__(self, id):
        self.cross_bar = CrossBar()
        self.switch_allocator = SwitchAllocator()
        self.id = int(id)
        self.processing_element = ProcessingElement(id)

    def run(self, simulator_context):
        self.cross_bar.run(simulator_context, self.id)
        self.switch_allocator.run(simulator_context, self.cross_bar, self.id)
        for buffer_name, buffer in self.cross_bar.input_buffers.items():
            buffer.run(simulator_context, self.id, buffer_name)

        self.processing_element.input_buffer.run(simulator_context, self.id, "pe")
        if len(self.processing_element.input_buffer.ready_buffer) > 0:
            flit = self.processing_element.input_buffer.peek()
            if flit.type == "tail":
                flit = self.processing_element.input_buffer.pop()
                flit.set_arrival_time(simulator_context["cycle_number"])
