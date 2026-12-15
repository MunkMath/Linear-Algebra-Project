from MatrixClass import Matrix

A = Matrix([1,2,3],[1,2,1])
B = Matrix([1,2],[4,1],[9,1])
C = Matrix([1,2,3],[9,2,1])

(A@B).display()
(A+C).display()
(A-C).display()