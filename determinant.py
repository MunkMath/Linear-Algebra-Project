from MatrixClass import Matrix
from VectorClass import Vector
import itertools
from rowoperations import *
from EntrySelections import *
from Echelonform import *


def det_22(x):

    "Computes the determinant of a 2x2 matrix. Fastest for 2x2-matrices!"

    if x.dimensions != (2,2):
        print("Not a 2x2-matrix, use det() function")
        return None

    else:
        det = ( x.entry(1,1)*x.entry(2,2) ) - ( x.entry(1,2)*x.entry(2,1) )
        return det




def diag_prod(x):

    "Computes determinant, preferably for 3x3 or above matrices, of a triangular matrix"

    diagonal = []
    index = 0
    det = 1
    while index < x.columncount:
        diagonal.append(x.entry(index+1,index+1))
        index += 1

    for entry in diagonal:
        det = det * entry
    
    return det




            




def det(x):

    "Computes determinant, preferably for 3x3 or above matrices, of a matrix"

    if x.dimension == (2,2):
        return det_22(x)
    else:
        y = EF(x)
        return diag_prod(y)
        



A = Matrix([1,2,2],[0,2,1],[0,0,8])
print(diag_prod2(A))
    