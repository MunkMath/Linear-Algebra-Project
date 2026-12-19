from MatrixClass import Matrix
from VectorClass import Vector
import itertools
from rowoperations import *
from EntrySelections import *







#So far, this will only work if number columns >= number of rows :(
#Working this way, you'd have to make an identical one for columns instead... 
def EF(x):

    #Setup
    M = x
    index = 1
    row_count = x.rowcount
    row_list = []
    

    pivot_step = col_pivot(M,index)

    #The while-loop is to skip zero columns, looking for first pivot.
    while pivot_step == 0:

        if index > M.columncount:
            break

        else:
            index += 1
            pivot_step = col_pivot(M,index)


    #If fully zeroes, we return nothing, else we start reducing
    if pivot_step == 0:
        print("Zero matrix entered")
        return None

    else:
        while M.rowcount>2:
            M = col_reduction(M,index)
            row = (M.rows)[0]
            row_list.append(row)
            M = row_submatrix(M,1)


    #This last piece handles the remaining two row cases manually
    last_index = (M.columncount - 1)



    return Matrix(*row_list)

    

     


   



#This example works:

A = Matrix([0,2,3],[1,1,1],[1,3,3])
B = EF(A)
B.display()


"""
C = Matrix([0,2,3],[0,1,1],[0,3,3])
D = EF(C)
D.display()
"""

"""
C = Matrix([0,2,3],[0,1,1],[0,3,3])
E = col_reduction(C,2)
E.display()
D = row_submatrix(E,1)
D.display()
"""