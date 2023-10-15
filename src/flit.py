class Flit():

    # Must take in a string argument representing the flit and set the
    # correct attributes for the object after parsing it.
    #
    # If the flit is a head flit then set:
    #       type  = "head"
    #       src   = <source-node-id>
    #       dest  = <destination-node-id>
    #  src and dest should be integers.
    # If the flit is a body flit then set:
    #       type  = "body"
    #       data  = <payload>
    # data should be an integer.
    # If the flit is a tail flit then set:
    #       type  = "tail"
    def __init__(self, flit):

        # MSB - gets type
        flit_type = flit[30:32]

        # Head Flit
        if flit_type == '00':
            self.type = "head"
            self.src = int(flit[15:30], 2)
            self.dest = int(flit[0:15], 2)

        # Body Flit
        elif flit_type == '01':
            self.type = "body"
            self.data = int(flit[0:30], 2)

        # Tail Flit
        elif flit_type == '10':
            self.type = "tail"

        # Invalid input
        else:
            raise ValueError("Unknown flit type")
        

        #For printing the attributes
    def __str__(self):
        if self.type == "head":
            return f"Type: {self.type}, Src: {self.src}, Dest: {self.dest}"
        elif self.type == "body":
            return f"Type: {self.type}, Data: {self.data}"
        else:
            return f"Type: {self.type}"

# Testing the Flit Class
'''
flit1 = '00000000000000100000000000000100'  # head flit with src=1, dest=1
flit2 = '00000000000000000000000000000101'  # body flit with data=1
flit3 = '00000000000000000000000000000110'  # tail flit

f1 = Flit(flit1)
f2 = Flit(flit2)
f3 = Flit(flit3)

print(f1)  # Output: Type: head, Src: 1, Dest: 1
print(f2)  # Output: Type: body, Data: 1
print(f3)  # Output: Type: tail
'''