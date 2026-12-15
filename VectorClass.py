'''This module contains the class for single vectors'''


from itertools import combinations
import numpy as np


class Vector():
	
	def __init__(self,*vector_coordinates):
		self.list = list(vector_coordinates)
		self.count = int(len(self.list))
		self.indices = list(range(1,self.count+1))
		


		# ~ This computes the norm
		# ~ It uses inner product, see bottom of module.
		self.norm = float(np.sqrt(self*self))
		
		# ~ This line stores vector tuple as a dictionary.
		'''
		self.dict = {}
		index = 1
		for entry in self.list:
			self.dict[index] = entry
			index += 1
		'''
	
		# ~ This gives normalized vector, as dict and list.
		'''
		self.normed_dict = {}
		index = 1
		for entry in self.list:
			normed_entry = entry/self.norm
			self.normed_dict[index] = normed_entry
			index += 1
		'''
		
		self.normed_list = []
		for entry in self.list:
			try:
				normed_entry = entry/self.norm
				self.normed_list.append(normed_entry)
			except ZeroDivisionError:
				self.normed_list.append(0)
				

			
			
		
		
	# ~ This just displays vector as a list
	def display(self):
		print(self.list)

			
	# ~ This displays the normalized vector
	def display_normalized(self):
		print(self.normed_list)
			
			
			
	
	
	
	
	# ~ Addition, scalar mult. and sub. for vectors in this class.
	def __rmul__(self,scalar):	
		scaled = []
		for i in range(self.count):
			result = self.list[i] * scalar
			scaled.append(result) 	
		return Vector(*scaled)
		
		
		
		
	def __add__(self,summand):
		if not isinstance(summand,Vector) or self.count != summand.count:
			print("Not both are viable vectors")
			return None
			
		else:
			sum_list = []
			for i in range(summand.count):
				result = self.list[i] + summand.list[i]
				sum_list.append(result)
			return Vector(*sum_list)
			
	

	
	def __sub__(self,summand):	
		if not isinstance(summand,Vector) or self.count != summand.count:
			print("Not both are viable vectors")
			return None
			
		else:
			result = self + (-1)*summand
			return result
		
		



			
	# ~ Below is inner product and format for vector*scalar.
	def __mul__(self,new):
		if not isinstance(new,Vector):
			return new*self
		
		if isinstance(new,Vector):
			total = 0
			index = 0
			while index < self.count:
				summand = self.list[index] * new.list[index]
				total += summand
				index += 1
			return total
			

	# ~ Angle between vectors.
	def angle(self,new):	
		if not isinstance(new,Vector) or self.count != new.count:
			print("Not both are viable vectors")
			return None
			
		else:
			fraction = self*new / (self.norm * new.norm)
			rad_angle = float(np.arccos(fraction))
			return rad_angle


	# ~ This functions checks whether vectors in a list are orthogonal.
	def orthogonal(self,*vectors):
		checklist = [self, *vectors]

		for v in combinations(checklist,2):
			if v*self != 0:
				return False
		return True



	# ~ Orthogonal projection. Input "onto"  is the vector projected onto.
	def projection(self,onto):
		try:
			fourier_coeff = (self*onto) / (onto*onto)
			return fourier_coeff * self
		except ZeroDivisionError:
			return None
			print("Vector projected onto is the zero vector")