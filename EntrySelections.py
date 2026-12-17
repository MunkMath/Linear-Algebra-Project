from VectorClass import Vector
from MatrixClass import Matrix
import itertools


def col_zero(x,j):

    "Function that targets first nonzero entry of a column, e.g. for pivot selections"
    "Enter matrix 'x' and 'j' for column number"
    "The output is the index starting from 0 to follow Python labelling"

    column_vector = x.col(j)
    column_list = column_vector.list
    column_length = x.rowcount
    index = 0

    while index < column_length:
        if column_list[index] == 0:
            return index
        else:
            index += 1