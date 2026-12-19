from MatrixClass import Matrix
from VectorClass import Vector
from EntrySelections import *
import itertools








def rows_subtract(x,k,j,i):

    """
    Subtracts k times j rows from i, rowi - k*rowj.
    """

    #Defining relevant vectors
    row_vectors = x.rows
    i_row = row_vectors[i-1]
    j_row = row_vectors[j-1]

    i_vec = Vector(*i_row)
    j_vec = Vector(*j_row)

    #Replacing old i row with new one and forms new matrix
    new_vector = i_vec - k*(j_vec)
    row_vectors[i-1] = new_vector.list

    return Matrix(*row_vectors)








def row_exchanges(x,i,j):

    """
    Exchanges i'th row with j'th row: In that order!
    """

    if i == j:
        return x

    else:
        #Defines relevant vectors to interchange
        row_vectors = x.rows
        i_row = row_vectors[i-1]
        j_row = row_vectors[j-1]


        row_vectors[i-1] = j_row
        row_vectors[j-1] = i_row


        return Matrix(*row_vectors)

    









def row_submatrix(x,i):

    """
    Deletes i'th row
    """

    newrows = x.rows
    del newrows[i-1]

    return Matrix(*newrows)





def col_submatrix(x,j):

    """
    Deletes j'th column
    """

    newcols = x.columns
    del newcols[j-1]

    transposed = Matrix(*newcols)
    return transposed.transpose()







"""
def col_reduction(x,j):

    
    Locates pivot, subtracts corresponding rows and moves pivot on top.
    x is matrix, j is the column number
    

    pivot = (col_pivot(x,j) + 1)

    pivotted_matrix = row_exchanges(x,1,pivot)

    pivot_value = pivotted_matrix.entry(1,j)

    index = 2
    while index <= pivotted_matrix.rowcount:
        divisor = pivotted_matrix.entry(index,j)/pivot_value
        pivotted_matrix = rows_subtract(pivotted_matrix,divisor,index,1)
        index += 1

    return pivotted_matrix
"""




