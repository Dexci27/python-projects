import re

def find_derivative(equ) :
	x = r'[-]*[\d]*[\.]?[\d]*x[-]*[\d]*[\.]?[\d]*'
	x_value = re.findall(x, equ)

	def derivative(equ) :
		f = r'[-]*\d*[\.]?\d*x'
		b = r'x[-]*\d*[\.]?\d*'
		m = re.search(f, equ).group()
		m2 = re.search(b, equ).group()
		m= m.replace('x', '')
		m2 = m2.replace('x', '')
		try :
			m = float(m)
		except :
			if '-' in m :
				m = -1.0
			else :
				m = 1.0
		try :
			m2 = float(m2)
		except :
			if '-' in m2 :
				m2 = -1.0
			else :
				m2 = 1.0
		if m2 != 2 and m2 != 1 :
			return f'{m*m2}x{m2-1}'
		elif m2 == 2 :
			return f'{m*m2}x'
		elif m2 == 1 :
			return f'{m}'
	derivative_list = []
	for i in x_value :
		derivative_list.append(derivative(i))
	return ' + '.join(derivative_list)
	
while True :
	print(find_derivative(input('''Enter the equation (in the form ax2 + bx + c)
	: ''')))