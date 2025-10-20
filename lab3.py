def main():
    K = int(input("Введите K: "))
    N = int(input("Введите N (кратное 2): "))

    B = [[1, 1],
        [2, 2]]

    C = [[4, 4],
        [3, 3]]

    D = [[2, 2],
        [4, 4]]

    E = [[3, 3],
        [1, 1]]

    print("Подматрица B:")
    for row in B:
        print(row)

    print("\nПодматрица C:")
    for row in C:
        print(row)

    print("\nПодматрица D:")
    for row in D:
        print(row)

    print("\nПодматрица E:")
    for row in E:
        print(row)

    half = N // 2
    A = [[0]*N for _ in range(N)]

    for i in range(half):
        for j in range(half):
            A[i][j] = E[i][j]
            A[i][j + half] = B[i][j]
            A[i + half][j] = D[i][j]
            A[i + half][j + half] = C[i][j]

    print("\nМатрица A:")
    for row in A:
        print(row)

    zeros_perimeter_2 = 0
    for i in range(half):
        for j in range(half):
            if i == 0 or i == half - 1 or j == 0 or j == half - 1:
                if C[i][j] == 0:
                    zeros_perimeter_2 += 1

    product_perimeter_4 = 1
    for i in range(half):
        for j in range(half):
            if i == 0 or i == half - 1 or j == 0 or j == half - 1:
                if C[i][j] != 0:
                    product_perimeter_4 *= C[i][j]

    F = [row[:] for row in A]

    if zeros_perimeter_2 > product_perimeter_4:
        for i in range(half):
            for j in range(half):
                E[i][j], E[half - i - 1][half - j - 1] = E[half - i - 1][half - j - 1], E[i][j]
    else:
        for i in range(half):
            for j in range(half):
                B[i][j], C[i][j] = C[i][j], B[i][j]

    print("\nИзменённые подматрицы после условия:")

    print("\nB:")
    for row in B:
        print(row)

    print("\nC:")
    for row in C:
        print(row)

    print("\nD:")
    for row in D:
        print(row)

    print("\nE:")
    for row in E:
        print(row)

    for i in range(half):
        for j in range(half):
            F[i][j] = E[i][j]
            F[i][j + half] = B[i][j]
            F[i + half][j] = D[i][j]
            F[i + half][j + half] = C[i][j]

    print("\nМатрица F:")
    for row in F:
        print(row)

    def transpose(M):
        return [[M[j][i] for j in range(len(M))] for i in range(len(M))]

    def add_matrix(X, Y):
        n = len(X)
        return [[X[i][j] + Y[i][j] for j in range(n)] for i in range(n)]

    def mult_number(M, k):
        return [[M[i][j] * k for j in range(len(M))] for i in range(len(M))]

    def mult_matrix(X, Y):
        n = len(X)
        res = [[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    res[i][j] += X[i][k] * Y[k][j]
        return res

    A_T = transpose(A)
    F_T = transpose(F)
    part1 = mult_matrix(mult_number(A_T, K), add_matrix(F, A))
    part2 = mult_number(F_T, K)
    result = [[part1[i][j] - part2[i][j] for j in range(N)] for i in range(N)]

    print("\nРезультат выражения ((K*A^T)*(F+A) - K*F^T):")
    for row in result:
        print(row)
    
if __name__ == '__main__':
    main()