from MatrixClass import Matrix
from VectorClass import Vector
import itertools
import EntrySelections
import rowoperations


def col_reduction(x,j):

    """
    Locates pivot, subtracts corresponding rows and moves pivot on top.
    x is matrix, j is the column number
    """

    pivot = col_pivot(x,j)
    nonzero_entries = col_nonzeroes(x,j)

    m = row_exchanges(x,1,pivot)
    rows = m.rows
    nonzero_entries = col_nonzeroes(m,j)

    index = 1
    pivotted_matrix = m

    while index <= m.rowcount:
        k = m.entry(index,j)
        m = row_sub(m,k,index,j)
        index += 1

    return pivotted_matrix

    



