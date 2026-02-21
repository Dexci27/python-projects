class Calculation :
	def __init__(self, operation) :
		self.operation = operation
	def find_numbers(self) :
		if '+' in self.operation or '-' in self.operation or '*' in self.operation or '÷' in self.operation:
			a = 0
			num2 = []
			b = 0
			for i in range(len(self.operation)) :
				try :
					num1 = int(self.operation[0 : b])
					c = b
				except :
					c = b
					pass
				b += 1
			for i in range(len(self.operation)) :
				try :
					num2.append(int(self.operation[a]))
				except :
					pass
				a += 1
		for i in range(len(str(num1))) :
			num2.pop(0)
		x = 1
		for i in range(len(num2)-1) :
			try :
				num2.insert(0, str(num2[0]) + str(num2[x]))
			except :
				pass
			x += 2
		num2 = int(num2[0])
		if '+' in self.operation :
			return num1 + num2
		elif '-' in self.operation :
			return num1 - num2
		elif '*' in self.operation :
			return num1*num2
		elif '÷' in self.operation :
			return num1/num2
while True :
	calculation1 = Calculation(input('Enter operation : '))
	print(calculation1.find_numbers())