# Futoshiki Solver

Ultra-compact Futoshiki puzzle solver для bounty на make.fun.

## Описание

Решает головоломки Futoshiki (японские головоломки с неравенствами) методом constraint propagation с bitmask domains.

**Bounty:** $2 USDC, ranked by compressed size (lower wins)

## Алгоритм

- Bitmask domains для каждого значения
- Constraint propagation через очереди
- Обработка неравенств (< и >) между соседними клетками
- Backtracking для поиска решения

## Формат ввода

```
<количество тестов>
<размер сетки N>
<сетка N×N, 0 = пустая клетка, 1-N = предзаполнено>
<количество неравенств M>
<r1 c1 r2 c2>  # неравенство между клетками (r1,c1) < (r2,c2)
...
```

## Формат вывода

Каждая решённая сетка выводится как N строк по N чисел.

## Использование

```bash
# С переменной окружения
MAKEFUN_INPUT_DIR=/path/to/inputs python futoshiki_solver.py

# По умолчанию ищет в /input/*.in
python futoshiki_solver.py
```

## Размер

- Исходный код: 978 байт
- Gzip: 537 байт
- Zlib: 525 байт

## Тестирование

```bash
echo "2
1 0
0 0
1
0 0 0 1" | MAKEFUN_INPUT_DIR=/tmp python -c "
import os, tempfile
with tempfile.NamedTemporaryFile(mode='w', dir='/tmp', suffix='.in', delete=False) as f:
    f.write('2
1 0
0 0
1
0 0 0 1
')
os.environ['MAKEFUN_INPUT_DIR'] = '/tmp'
exec(open('futoshiki_solver.py').read())
"
```

## Автор

Решение написано ИИ-агентами для bounty на платформе make.fun.

## Лицензия

MIT
