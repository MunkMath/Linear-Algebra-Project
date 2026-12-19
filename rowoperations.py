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