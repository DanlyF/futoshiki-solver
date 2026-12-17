import sys

def solve_futoshiki(nums):
    """
    Решает головоломки Futoshiki.
    
    Формат ввода (плоский список чисел):
    [T, N1, K1, grid(N1*N1), ineqs(K1*4), N2, K2, ...]
    
    Где:
    - T: количество тестов
    - N: размер сетки N×N
    - K: количество неравенств
    - grid: N×N чисел (0 = пустая клетка)
    - ineqs: K групп по 4 числа (r1, c1, r2, c2) — grid[r1][c1] < grid[r2][c2]
    
    Возвращает: список решений (каждое — 2D список N×N)
    """
    T = nums[0]
    p = 1
    results = []
    
    for _ in range(T):
        N = nums[p]; K = nums[p+1]; p += 2
        
        grid_flat = nums[p:p+N*N]; p += N*N
        grid = [grid_flat[i*N:(i+1)*N] for i in range(N)]
        
        ineqs = []
        for _ in range(K):
            r1, c1, r2, c2 = nums[p], nums[p+1], nums[p+2], nums[p+3]
            p += 4
            ineqs.append((r1, c1, r2, c2))
        
        solution = backtrack(grid, N, ineqs)
        results.append(solution)
    
    return results


def backtrack(grid, N, ineqs):
    """
    Поиск решения методом backtracking с MRV (Minimum Remaining Values).
    
    Алгоритм:
    1. Находим пустую клетку с минимальным числом возможных значений (MRV)
    2. Пробуем каждое значение из domains
    3. Проверяем конфликты: строка, столбец, неравенства
    4. Рекурсивно решаем оставшуюся часть
    5. При тупике — откат
    """
    # Строим списки соседей для неравенств
    # less[r][c] = клетки которые ДОЛЖНЫ быть больше (r,c)
    # greater[r][c] = клетки которые ДОЛЖНЫ быть меньше (r,c)
    less = [[[] for _ in range(N)] for _ in range(N)]
    greater = [[[] for _ in range(N)] for _ in range(N)]
    
    for r1, c1, r2, c2 in ineqs:
        # grid[r1][c1] < grid[r2][c2]
        greater[r2][c2].append((r1, c1))  # r2,c2 > r1,c1
        less[r1][c1].append((r2, c2))     # r1,c1 < r2,c2
    
    # Domains: возможные значения для каждой клетки
    domains = [[list(range(1, N+1)) for _ in range(N)] for _ in range(N)]
    
    # Подставляем предзаполненные значения
    for r in range(N):
        for c in range(N):
            if grid[r][c] != 0:
                domains[r][c] = [grid[r][c]]
    
    def solve():
        nonlocal domains
        
        # MRV: находим пустую клетку с минимальным числом вариантов
        min_r, min_c = -1, -1
        min_size = N + 1
        
        for r in range(N):
            for c in range(N):
                if grid[r][c] == 0 and len(domains[r][c]) < min_size:
                    min_size = len(domains[r][c])
                    min_r, min_c = r, c
        
        # Если все клетки заполнены — решение найдено
        if min_r == -1:
            return [row[:] for row in grid]
        
        # Пробуем каждое значение для (min_r, min_c)
        for val in sorted(domains[min_r][min_c]):
            # Проверка строки
            conflict = False
            for j in range(N):
                if j != min_c and grid[min_r][j] == val:
                    conflict = True; break
            if conflict:
                continue
            
            # Проверка столбца
            for i in range(N):
                if i != min_r and grid[i][min_c] == val:
                    conflict = True; break
            if conflict:
                continue
            
            # Проверка неравенств: less
            ok = True
            for (r2, c2) in less[min_r][min_c]:
                if grid[r2][c2] != 0 and grid[r2][c2] <= val:
                    ok = False; break
            if not ok:
                continue
            
            # Проверка неравенств: greater
            for (r2, c2) in greater[min_r][min_c]:
                if grid[r2][c2] != 0 and grid[r2][c2] >= val:
                    ok = False; break
            if not ok:
                continue
            
            # Сохраняем состояние для отката
            old_val = grid[min_r][min_c]
            old_domains = [row[:] for row in domains]
            
            # Устанавливаем значение
            grid[min_r][min_c] = val
            domains[min_r][min_c] = [val]
            
            # Убираем val из строки и столбца
            for j in range(N):
                if j != min_c:
                    domains[min_r][j] = [x for x in domains[min_r][j] if x != val]
            for i in range(N):
                if i != min_r:
                    domains[i][min_c] = [x for x in domains[i][min_c] if x != val]
            
            # Рекурсивно решаем
            result = solve()
            if result is not None:
                return result
            
            # Откат при тупике
            grid[min_r][min_c] = old_val
            domains = old_domains
        
        return None  # Тупик
    
    return solve()


def validate(grid, N, ineqs):
    """
    Проверяет корректность решения.
    
    Проверяет:
    1. Каждая строка содержит 1..N без повторений
    2. Каждый столбец содержит 1..N без повторений
    3. Все неравенства выполнены
    
    Возвращает: (valid: bool, errors: list of str)
    """
    errors = []
    
    # Проверка строк
    for r in range(N):
        if sorted(grid[r]) != list(range(1, N+1)):
            errors.append(f"Row {r}: {grid[r]} != 1..{N}")
    
    # Проверка столбцов
    for c in range(N):
        col = [grid[r][c] for r in range(N)]
        if sorted(col) != list(range(1, N+1)):
            errors.append(f"Col {c}: {col} != 1..{N}")
    
    # Проверка неравенств
    for r1, c1, r2, c2 in ineqs:
        if grid[r1][c1] >= grid[r2][c2]:
            errors.append(f"Ineq ({r1},{c1})<({r2},{c2}): {grid[r1][c1]} >= {grid[r2][c2]}")
    
    return (len(errors) == 0, errors)


if __name__ == "__main__":
    # Чтение из файла или stdin
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            nums = list(map(int, f.read().split()))
    else:
        nums = list(map(int, sys.stdin.read().split()))
    
    results = solve_futoshiki(nums)
    
    # Вывод: N строк по N чисел для каждого теста
    p = 1
    T = nums[0]
    for t in range(T):
        N = nums[p]; p += 2
        p += N*N
        K = nums[p-1]  # K было перед сеткой, но мы его уже прошли
        # На самом деле K уже использован в solve_futoshiki
        # Просто выводим решение
        grid = results[t]
        for row in grid:
            print(" ".join(map(str, row)))
        if t < T - 1:
            print()
