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
        raise NotImplementedError
