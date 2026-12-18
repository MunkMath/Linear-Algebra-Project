from MatrixClass import Matrix
from VectorClass import Vector
import itertools
from rowoperations import *
from EntrySelections import *


def col_reduction(x,j):

    """
    Locates pivot, subtracts corresponding rows and moves pivot on top.
    x is matrix, j is the column number
    """

    pivot = (col_pivot(x,j) + 1)

    if pivot == 1:
        pivotted_matrix = x
    else:
        pivotted_matrix = row_exchanges(x,1,pivot)

    pivot_value = pivotted_matrix.entry(1,j)

    index = 2
    while index <= pivotted_matrix.rowcount:
        divisor = pivotted_matrix.entry(index,j)/pivot_value
        pivotted_matrix = rows_sub(pivotted_matrix,divisor,index,1)
        index += 1

    return pivotted_matrix
#ONLY MISSING THING!! FIX IT



def row_submatrix(x,i):

    """
    Deletes i'th row
    """

    be_gone = x.rows[i - 1]
    newrows = []
    for row in x.rows:
        if row != be_gone:
            newrows.append(row)

    return Matrix(*newrows)




def col_submatrix(x,j):

    """
    Deletes j'th column
    """

    be_gone = x.columns[j-1]
    newcols = []
    for col in x.columns:
        if col != be_gone:
            newcols.append(col)

    transposed = Matrix(*newcols)
    return transposed.transpose()




"""
def Ref(x):

    rowindex = 1
    colindex = 1
    rows_listed = []
    matrix = x

    while matrix.rowcount > 2:
        #Forms pivot reduced matrix
        matrix = col_reduction(matrix,colindex)

        #Locks in pivotrow and adds to list
        row_reduced = (matrix.rows)[0]
        rows_listed.append(row_reduced)

        #Remove column and row
        matrix = row_submatrix(matrix,1)

        
    final_index = (matrix.columncount - 1)
    divisor = matrix.entry(index,1)/pivot_value
    pivotted_matrix = rows_sub(pivotted_matrix,divisor,index,1)
    
    rows_listed.append(matrix.rows[0])
    rows_listed.append(matrix.rows[1])

    return Matrix(*rows_listed)
"""



A = Matrix([0,2,3],[0,2,2])
p = col_pivot(A,2)
pivot = p + 1
print(pivot)
A.display()
B = row_exchanges(A,1,pivot)
B.display()
