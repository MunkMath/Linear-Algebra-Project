from MatrixClass import Matrix
from VectorClass import Vector
import itertools
from  rowoperations import *
from EntrySelections import *

"""
def col_reduction(x,j):

    
    Locates pivot, subtracts corresponding rows and moves pivot on top.
    x is matrix, j is the column number
    

    pivot = col_pivot(x,j)
    m = row_exchanges(x,1,pivot)

    index = 1
    pivotted_matrix = m

    while index <= m.rowcount:
        k = m.entry(index,j)
        m = rows_sub(m,k,index,j)
        index += 1

    return pivotted_matrix



B = col_reduction(A,1)
"""

A = Matrix([0,1,2],[1,2,3],[2,4,6])
print(col_pivot(A,1))