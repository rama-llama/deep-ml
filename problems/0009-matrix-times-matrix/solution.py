def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    
    if(len(a[0]) == len(b)):
        new_matrix = []
        for i in range(len(a)):
            mat = []
            for x in range(len(b[0])):
                total = 0
                for j in range(len(b)):
                    total+=a[i][j]*b[j][x]
                mat.append(total)
                
            new_matrix.append(mat)
        return new_matrix
    else:
        return -1