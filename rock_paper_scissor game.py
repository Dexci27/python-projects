#rock paper scissor game
#the argument is number of rounds
def rps_game(round) :
	
	
	#another function for the rules
	#arguments are player and computer choices respectively
	def rules(player) :
		# import the module for the computer to randomly pick 
		from random import choice as choose
		#list of possible choice i.e rock, paper or scissor
		possible_choice = ['rock', 'paper', 'scissor']
		#computer choice
		computer = choose(possible_choice)
		#show what the computer choosed
		print(computer)
	
		if player == computer :
			return 'It is a draw'
			
		if player == 'rock' :
			if computer == 'paper' :
				return 'computer won'
			elif computer == 'scissor' :
				return 'player won'
				
		elif player == 'paper' :
			if computer == 'scissor' :
				return 'computer won'
			elif computer == 'rock' :
				return 'player won'
				
		elif player == 'scissor' :
			if computer == 'rock' :
				return 'computer won'
			elif computer == 'paper' :
				return 'player won'
				
		else :
			raise ValueError
	
	#putting the rules in a variable and printing the variable
	rule = rules(input('Enter your choice : '))
	if round <= 1 :
		while 'draw' in rule :
			rule = rules(input('Enter your choice : '))
		return rule
	else : 
		print(rule)
	
	#variables that contain the scores
	p_score = 0 #for player
	c_score = 0 #for computer 
	
	for i in range(round-1) :
		while 'draw' in rule :
			rule = rules(input('Enter your choice : '))
			print(rule)
		if 'player' in rule :
			p_score += 1
		elif 'computer' in rule :
			c_score += 1
		rule = rules(input('Enter your choice : '))
		print(rule)
		
	for i in range(1) :
		while 'draw' in rule :
			rule = rules(input('Enter your choice : '))
			print(rule)
		if 'player' in rule :
			p_score += 1
		elif 'computer' in rule :
			c_score += 1
	
	
	if round > 1 : #so that if round == 1 it displays who won only once
		print('And the winner is : ')
		from time import sleep
		sleep(5)
		if p_score > c_score :
			return f'''The player 
player : {p_score} 
computer : {c_score}'''
		elif p_score < c_score :
			return f'''The computer  
computer : {c_score}
player : {p_score}'''
		else :
			return f'''There is no winner it is a draw 
player : {p_score} 
computer : {c_score}'''
		
		
print(rps_game(int(input('How many rounds do you want the game to last : '))))