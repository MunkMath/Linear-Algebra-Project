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




def EF(x):

    colindex = 1
    rows_listed = []
    matrix = x

    while matrix.rowcount > 2:
        #Forms pivot reduced matrix
        matrix = col_reduction(matrix,colindex)

        #Locks in pivotrow and adds to list
        row_reduced = (matrix.rows)[0]
        rows_listed.append(row_reduced)

        #Remove row
        matrix = row_submatrix(matrix,1)
        colindex +=1
        
    final_index = (matrix.columncount - 1)
    pivot = col_pivot(matrix,final_index) + 1
    pivot_value = matrix.entry(pivot,final_index)

    divisor = matrix.entry(1,final_index)/pivot_value
    pivotted_matrix = rows_sub(matrix,divisor,final_index,1)
    
    rows_listed.append(pivotted_matrix.rows[0])
    rows_listed.append(pivotted_matrix.rows[1])

    return Matrix(*rows_listed)




A = Matrix([0,2,3],[1,1,1],[1,3,3])
B = EF(A)
B.display()
