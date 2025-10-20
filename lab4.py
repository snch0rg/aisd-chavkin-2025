
import numpy as np
import matplotlib.pyplot as plt

def read_inputs():
    K = int(input("Введите K: "))
    N = int(input("Введите N (чётное): "))
    if N % 2 != 0 or N < 2:
        raise SystemExit("N должно быть чётным и >= 2")
    return K, N

def build_block(n, name="B", debug=False):
    if debug:
        base = {"B": 1, "C": 100, "D": 200, "E": 300}.get(name, 0)
        vals = np.arange(base + 1, base + 1 + n * n)
        return vals.reshape((n, n))
    else:
        return np.random.randint(-10, 11, size=(n, n))

def count_zeros_and_prod_on_perimeter(mat):
    n = mat.shape[0]
    top = mat[0, :]
    bottom = mat[-1, :]
    left = mat[1:-1, 0] if n > 2 else np.array([], dtype=mat.dtype)
    right = mat[1:-1, -1] if n > 2 else np.array([], dtype=mat.dtype)
    perim = np.concatenate([top, right, bottom[::-1], left[::-1]]) if n >= 2 else top
    count_zeros = np.count_nonzero(perim == 0)
    prod = int(np.prod(perim)) if perim.size > 0 else 0
    return count_zeros, prod, perim

def swap_blocks_symmetrically(F, i1, j1, i2, j2):
    k = F.shape[0] // 2
    a = np.copy(F[i1*k:(i1+1)*k, j1*k:(j1+1)*k])
    b = np.copy(F[i2*k:(i2+1)*k, j2*k:(j2+1)*k])
    F[i1*k:(i1+1)*k, j1*k:(j1+1)*k] = b[::-1, ::-1]
    F[i2*k:(i2+1)*k, j2*k:(j2+1)*k] = a[::-1, ::-1]
    return F

def swap_blocks_nonsymmetric(F, i1, j1, i2, j2):
    k = F.shape[0] // 2
    a = np.copy(F[i1*k:(i1+1)*k, j1*k:(j1+1)*k])
    b = np.copy(F[i2*k:(i2+1)*k, j2*k:(j2+1)*k])
    F[i1*k:(i1+1)*k, j1*k:(j1+1)*k] = b
    F[i2*k:(i2+1)*k, j2*k:(j2+1)*k] = a
    return F

def print_matrix(name, M):
    print(f"\n{name}:\n{M}")

def main(debug=True):
    K, N = read_inputs()
    half = N // 2
    B = build_block(half, "B", debug)
    C = build_block(half, "C", debug)
    D = build_block(half, "D", debug)
    E = build_block(half, "E", debug)
    A = np.vstack((np.hstack((B, C)), np.hstack((D, E))))
    print_matrix("A", A)
    F = A.copy()
    count_zeros, prod_perim, perim = count_zeros_and_prod_on_perimeter(C)
    print(f"\nПериметр C: {perim}")
    print(f"Нули: {count_zeros}, Произведение: {prod_perim}")
    if count_zeros > prod_perim:
        print("Симметричный обмен C и E")
        F = swap_blocks_symmetrically(F, 0, 1, 1, 1)
    else:
        print("Несимметричный обмен C и B")
        F = swap_blocks_nonsymmetric(F, 0, 1, 0, 0)
    print_matrix("F", F)
    try:
        detA = float(np.linalg.det(A))
    except:
        detA = None
    sum_diag_F = float(np.trace(F))
    print(f"\ndet(A) = {detA}")
    print(f"sum(diag(F)) = {sum_diag_F}")
    G = np.tril(A)
    print_matrix("G", G)
    result = None
    if detA is not None and detA > sum_diag_F:
        print("Вычисляем: inv(A) @ A.T - K * F")
        try:
            A_inv = np.linalg.inv(A)
            result = A_inv @ A.T - K * F
        except np.linalg.LinAlgError:
            pass
    if result is None:
        print("Вычисляем: (A + G - inv(F)) * K")
        try:
            F_inv = np.linalg.inv(F)
            result = (A + G - F_inv) * K
        except np.linalg.LinAlgError:
            F_pinv = np.linalg.pinv(F)
            result = (A + G - F_pinv) * K
    print_matrix("Result", result)
    plt.figure(figsize=(6,5))
    plt.title("Heatmap F")
    plt.imshow(F, aspect='equal')
    plt.colorbar()
    plt.tight_layout()
    plt.figure(figsize=(6,4))
    plt.title("Гистограмма элементов F")
    plt.hist(F.ravel(), bins=20)
    plt.tight_layout()
    plt.figure(figsize=(7,4))
    plt.title("Суммы по строкам F")
    plt.bar(np.arange(1, F.shape[0]+1), F.sum(axis=1))
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main(debug=True)