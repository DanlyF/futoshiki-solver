import sys
sys.path.insert(0, "/work")
from futoshiki_solver import solve_futoshiki, validate

def run_test(name, nums, expected_ineqs, N):
    """Запускает тест и проверяет валидатором."""
    print(f"=== {name} ===")
    results = solve_futoshiki(nums)
    grid = results[0]
    
    print("Grid:")
    for row in grid:
        print(row)
    
    valid, errors = validate(grid, N, expected_ineqs)
    print(f"Valid: {valid}")
    
    if not valid:
        print("Errors:")
        for e in errors:
            print(f"  - {e}")
    
    return valid

# Тест 1: 2x2 из README
# T=1, N=2, K=1, grid=0 0 0 0, ineq: (0,0)<(0,1)
nums1 = [1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 1]
t1 = run_test("ТЕСТ 1: 2x2 из README", nums1, [(0,0,0,1)], 2)

# Тест 2: 3x3 с цепочкой неравенств
# T=1, N=3, K=2, grid=9×0, ineq: (0,0)<(0,1), (0,1)<(0,2)
nums2 = [1, 3, 2] + [0]*9 + [0,0,0,1, 0,1,0,2]
t2 = run_test("ТЕСТ 2: 3x3 с цепочкой", nums2, [(0,0,0,1), (0,1,0,2)], 3)

# Тест 3: 2x2 с предзаполненной клеткой
# grid[0][0]=1, ineq: (0,0)<(0,1)
nums3 = [1, 2, 1, 1, 0, 0, 0, 0, 0, 0, 1]
t3 = run_test("ТЕСТ 3: 2x2 с подсказкой", nums3, [(0,0,0,1)], 2)

# Тест 4: 3x3 без неравенств (латинский квадрат)
nums4 = [1, 3, 0] + [0]*9
t4 = run_test("ТЕСТ 4: 3x3 без неравенств", nums4, [], 3)

# Тест 5: 2x2 вертикальное неравенство
# ineq: (0,0)<(1,0)
nums5 = [1, 2, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0]
t5 = run_test("ТЕСТ 5: 2x2 вертикальное", nums5, [(0,0,1,0)], 2)

print("\n" + "="*40)
if all([t1, t2, t3, t4, t5]):
    print("ВСЕ ТЕСТЫ ПРОШЛИ ✓")
    sys.exit(0)
else:
    print("ЕСТЬ ОШИБКИ ✗")
    sys.exit(1)
