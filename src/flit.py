class Flit():
    def __init__(self, flit, insertion_cycle, curr_unit):
        self.latency = 0
        self.insertion_cycle = insertion_cycle
        self.curr_unit = curr_unit

        flit_type = flit[30:32]
        if flit_type == "00":
            self.type = "head"
            self.src = int(flit[15:30], 2)
            self.dest = int(flit[0:15], 2)
        elif flit_type == "01":
            self.type = "body"
            self.data = int(flit[0:30], 2)
        elif flit_type == "10":
            self.type = "tail"
        else:
            raise Exception("Unknown flit type")

    def __str__(self):
        if self.type == "head":
            return f"<flit: {{type: {self.type}, src: {self.src}, dest: {self.dest}}}>"
        elif self.type == "body":
            return f"<flit: {{type: {self.type}, data: {self.data}}}>"
        else:
            return f"<flit: {{type: {self.type}}}>"
