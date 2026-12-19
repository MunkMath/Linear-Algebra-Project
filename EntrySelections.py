from VectorClass import Vector
from MatrixClass import Matrix
import itertools


def col_zero(x,j):

    """
    Function that targets first zero entry of a column, e.g. for determinants
    Enter matrix 'x' and 'j' for column number
    The output is the index starting from 0 to follow Python labelling
    """

    column_vector = x.col(j)
    column_list = column_vector.list
    column_length = x.rowcount
    index = 0

    while index < column_length:
        if column_list[index] == 0:
            return index
        else:
            index += 1




def col_pivot(x,j):

    """
    Function that targets first nonzero entry of a column, e.g. for pivots
    Enter matrix 'x' and 'j' for column number
    """

    nonzeroes = col_nonzeroes(x,j)

    if nonzeroes == []:
        return 0
    else:
        return (nonzeroes[0]+1)





def pivots(x):
    pivotlist = []
    index = 0

    while index in range(x.columncount):
        pivot = col_pivot(x,index+1)
        pivotlist.append(pivot)
        index += 1

    return pivotlist





def col_nonzeroes(x,j):

    """
    Finds and lists all indices with nonzeroes entries of j'th column. Pivot is first entry
    """
    
    column_vector = x.col(j)
    column_length = x.rowcount
    column_list = column_vector.list

    index = 0
    zeroes_indices = []

    while index  < column_length:
        if column_list[index] != 0:
            zeroes_indices.append(index)
            index += 1
        else:
            index += 1

    return zeroes_indices



"""
A = Matrix([0,1,2,0],[0,2,1,0],[0,0,0,1])
A.display()
print(col_nonzeroes(A,1))
print(col_nonzeroes(A,2))
print(col_nonzeroes(A,3))
print(col_nonzeroes(A,4))
print(col_pivot(A,1))
print(col_pivot(A,2))
print(col_pivot(A,3))
print(col_pivot(A,4))
print(pivots(A))
"""