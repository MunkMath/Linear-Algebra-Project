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
    m = row_exchanges(x,1,pivot)
    pivot_value = m.entry(1,j)

    index = 2
    while index <= m.rowcount:
        divisor = m.entry(index,j)/pivot_value
        m = rows_sub(m,divisor,index,1)
        index += 1

    return m




def row_submatrix(x,i):

    """
    Deletes i'th row and j'th column
    """

    be_gone = x.rows[i - 1]
    newrows = []
    for row in x.rows:
        if row != be_gone:
            newrows.append(row)

    return Matrix(*newrows)


A = Matrix([0,1,2],[1,2,3],[2,4,6])
#B = row_submatrix(A,2)
#C = col_reduction(A,1)
#C.display()
#A.display()
#B.display()

