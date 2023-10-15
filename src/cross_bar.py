class CrossBar():


	
	# Set:
	# 	output_ports = 	{
	# 		"north" : None,
	# 		"south" : None,
	# 		"west"  : None,
	# 		"east"  : None,
	# 	}
	#		input_buffers = {
	# 		"north" : Buffer(),
	# 		"south" : Buffer(),
	# 		"west"  : Buffer(),
	# 		"east"  : Buffer(),
	# 	}
	#		active_input_buffer = None
	#		active_output_port	= None
	# These will be used to store the connected
	# ports and the input buffers
	def __init__(self):

		self.output_ports = {
			"north" : None,
			"south" : None,
			"west"  : None,
			"east"  : None,
			"pe"    : None,
		}

		
		self.input_buffers = {
			"north": Buffer(),
			"south": Buffer(),
			"west": Buffer(),
			"east": Buffer(),
			"pe": Buffer()
		}

		self.active_input_buffer = None
		self.active_output_port	= None

		raise NotImplementedError

	# If the active ports are None i.e. the cross bar
	# is not connected do nothing. Else pop a flit
	# from the active_input_buffer and push it into the 
	# active_output_port
	def run(self, simulator_context):
		if(self.active_input_buffer == None and self.active_output_port == None):
			pass
		else:
			flit = self.active_input_buffer.pop()
			#how do i push this flit to the active output port?
			self.active_output_port.push(flit)


		raise NotImplementedError
	


