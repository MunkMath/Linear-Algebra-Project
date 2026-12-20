from MatrixClass import Matrix
from VectorClass import Vector
import itertools
from rowoperations import *
from EntrySelections import *





def col_reduction(x,j):

    pivot = col_pivot(x,j)
    pivot_value = x.entry(pivot,j)

    if pivot == 1:
        M = x
    else:
        M = row_exchanges(x,pivot,1)

    index = 2
    while index <= x.rowcount:
        divisor = M.entry(index,j) / pivot_value
        M = rows_subtract(M,divisor,1,index)
        index += 1

    return M
    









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

    k = 0
    while k < len(pivots(M)):
        if pivots(M)[k] == 0:
            k+=1
        else:
            break

    M = col_reduction(M,k+1)
    row_one = M.rows[0]
    row_two = M.rows[1]

    row_list.append(row_one)
    row_list.append(row_two)

    return Matrix(*row_list)

    

     


   



#This example works:
"""
A = Matrix([0,2,3],[1,1,1],[1,3,3])
B = Matrix([0,2,3],[0,2,2])
C = EF(A)
C.display()



C = Matrix([0,2,3],[0,1,1],[0,3,3])
D = EF(C)
D.display()
"""