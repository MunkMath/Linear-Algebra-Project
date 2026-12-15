'''This modules contains basics for matrices without bigger algoritms'''

import numpy as np
from VectorClass import Vector


class Matrix():
	
	# ~ One must enter the rows of the matrix in order at rows
	def __init__(self, *rows):
		self.rows = list(rows)
		
			
	# ~ Columns of the matrix
		columnList = []
		index = 0
		dummycount = self.rows[0]
		
		while index < len(dummycount):
			new_column = []
			
			for row in self.rows:
				indexed_entry = row[index]
				new_column.append(indexed_entry)
			columnList.append(new_column)
			index += 1
				
		self.columns = columnList
		
	
		
		# ~ Row vector conversion and matrix via rows
		matrixrows = []
		for row in rows:
			vec = Vector(*row)
			matrixrows.append(vec)
		self.matrixrows = matrixrows
		
			

				
	
	# ~ Column matrix conversion
		matrixcolumnsvec = []
		for column in self.columns:
			veccol = Vector(*column)
			matrixcolumnsvec.append(veccol)
			
		self.matrixcolumns = matrixcolumnsvec


		# ~ Dimensions for matrix
		self.columncount = len(self.matrixcolumns)
		self.rowcount = len(self.matrixrows)
		self.dimensions = (self.rowcount, self.columncount)



	# ~ Code for i'th row extraction
	def row(self,i):
		if i<0 or i>self.rowcount:
			print("Invalid entry index")
			return None
		row = self.matrixrows[i-1]
		return row
		
	def showrow(self,i):
		vector = self.row(i)
		print(vector.list)
		
		
		
	# ~ Code for j'th column extraction
	def col(self,j):
		if j<0 or j>self.columncount:
			print("Invalid entry index")
			return None
		col = self.matrixcolumns[j-1]
		return col
		
	def showcol(self,j):
		vector = self.col(j)
		for coordinate in vector.list:
			print("[ " + str(coordinate) + " ]")
	
	
	
	# ~ Code for entry (i,j) extraction
	# ~ It uses matrix acting on vector action code, see below.
	def entry(self,i,j):
		
		'''First lines construct basis vector'''
		basis_i = []
		index = 0
		while index < self.columncount:
			if index == (i- 1):
				basis_i.append(1)
				index += 1
			else:
				basis_i.append(0)
				index += 1
		basis = Vector(*basis_i)		
		
		'''This forms the j'th column, then the i'th entry from it'''
		columnj = self.col(j)
		return columnj * basis
		
		
		
	def showentry(self,i,j):
		print(self.entry(i,j))
	
	
	
	
	
	# ~ This displays the matrix. If different sized vectors are used
	# ~ it adds zeroes artificially (we embed into highest dimension)
	def display(self):
		for rowvector in self.matrixrows:
			printable = rowvector.list
			
			# ~ while len(printable) < self.rowindexmax:
				# ~ printable.append(0)
				
			print(printable)
		print(str(self.rowcount) + "x" + str(self.columncount) + 
		" matrix ")



	def transpose(self):
		return Matrix(*self.columns)
		








	# ~ Code for matrix addition, subtraction and scalarmult.
	def __add__(self,summand):

		if not isinstance(summand,Matrix):
			return None
			
		if self.dimensions != summand.dimensions:
			print("Incompatible matrices")
			return None
		
		else:
			sum_list = []
			index = 0
			
			while index < len(self.matrixrows):
				vectorsum = self.matrixrows[index] + summand.matrixrows[index]
				sum_entry = vectorsum.list 
				sum_list.append(sum_entry)
				index += 1
				
			return Matrix(*sum_list)
		
	
	
	
	def __rmul__(self,scalar):
		
		if not (isinstance(scalar,float) or isinstance(scalar,int)):
			print("One input is not a scalar")
			return None
			
		else:
			scaled_list = []
			index = 0
		
			while index < len(self.matrixrows):
				vectorscaled = scalar*self.matrixrows[index]
				scaled_entry = vectorscaled.list
				scaled_list.append(scaled_entry)
				index += 1
		
			return Matrix(*scaled_list)
			
			
				
			
	def __sub__(self,summand):
		if not isinstance(summand,Matrix):
			return None
			
		if self.dimensions != summand.dimensions:
			print("Incompatible matrices")
			return None
		
		else:
			negative = (-1)*summand
			return self + negative






	# ~ Matrix acting on a vector
	def __mul__(self,vector):
				
		if self.columncount != vector.count:
			print("Incompatible dimensions entered")
			return None
		
		product = []
		for row in self.matrixrows:
			productcoordinate = row*vector
			product.append(productcoordinate)
		
		return Vector(*product)




	# ~ Matrix multiplication
	# ~ Used in computations as a @
	def __matmul__(self,new):
		
		if self.columncount != new.rowcount:
			print("Incompatible matrix dimensions")
			return None
			
		else:
			newcolumns = []
			computes = new.columncount
			
			for i in range(computes):
				colvector = new.col(i+1)
				colproduct = (self*colvector).list
				newcolumns.append(colproduct)
				tmatrix = Matrix(*newcolumns)
			matrixproduct = tmatrix.transpose()
				
		return matrixproduct

