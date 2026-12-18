from MatrixClass import Matrix
from VectorClass import Vector
from EntrySelections import *
import itertools


def rows_sub(x,k,i,j):

    """
    Subtracts j rows from each other, rowi - k*rowj.
    """

    #Computes new row
    row_vectors = x.rows
    i_row = row_vectors[i-1]
    j_row = row_vectors[j-1]

    i_vec = Vector(*i_row)
    j_vec = Vector(*j_row)

    i_newrow = i_vec - k*(j_vec)
    i_newlist = i_newrow.list


    #Replacing old i row with new one and forms new matrix
    newrows = []
    index = 0
    while index < x.rowcount:
        row = row_vectors[index]

        if index == (i-1):
            newrows.append(i_newlist)
            index += 1
        else: 
            newrows.append(row)
            index += 1

    return Matrix(*newrows)

    



def row_exchanges(x,i,j):

    """
    Exchanges i'th row with j'th row: In that order!
    """

    if i == j:
        return x

    else:

        row_vectors = x.rows
        i_row = row_vectors[i-1]
        j_row = row_vectors[j-1]

        newrows = []
        index = 0
        while index < i-1:
            row = row_vectors[index]
            newrows.append(row)
            index += 1

        newrows.append(j_row)
        index += 1

        while index < j-1:
            row = row_vectors[index]
            newrows.append(row)
            index += 1

        newrows.append(i_row)
        index += 1

        while index < x.rowcount:
            row = row_vectors[index]
            newrows.append(row)
            index += 1

        return Matrix(*newrows)


A = Matrix([0,2,3],[0,2,2])
B = row_exchanges(A,1,1)
B.display()
