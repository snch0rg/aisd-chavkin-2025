import time
import matplotlib.pyplot as plt

class FunctionCalculator:
    def __init__(self):
        self.factorial_cache = {}
        self.recursive_cache = {}
    
    def factorial(self, n):
        if n in self.factorial_cache:
            return self.factorial_cache[n]
        
        if n == 0 or n == 1:
            result = 1
        else:
            result = n * self.factorial(n - 1)
        
        self.factorial_cache[n] = result
        return result
    
    def recursive_F(self, n):
        if n == 1 or n == 2:
            return 1
        
        if n in self.recursive_cache:
            return self.recursive_cache[n]
        
        sign = 1 if n % 2 == 0 else -1
        result = sign * (self.recursive_F(n - 1) - self.factorial(n + 2))
        
        self.recursive_cache[n] = result
        return result
    
    def iterative_F(self, n):
        if n == 1 or n == 2:
            return 1
        
        f_prev = 1
        for i in range(3, n + 1):
            sign = 1 if i % 2 == 0 else -1
            f_current = sign * (f_prev - self.factorial(i + 2))
            f_prev = f_current
        
        return f_prev

def measure_time(func, *args):
    start_time = time.time()
    result = func(*args)
    end_time = time.time()
    return result, end_time - start_time

def main():
    calculator = FunctionCalculator()
    
    test_values = list(range(1, 16))
    
    results = []
    
    for n in test_values:
        try:
            rec_result, rec_time = measure_time(calculator.recursive_F, n)
            it_result, it_time = measure_time(calculator.iterative_F, n)
            
            results.append({
                'n': n,
                'recursive': rec_result,
                'iterative': it_result,
                'rec_time': rec_time,
                'it_time': it_time
            })
            
        except RecursionError:
            print(f"Рекурсивное вычисление прервано при n={n} (превышена глубина рекурсии)")
            break
        except Exception as e:
            print(f"Ошибка при n={n}: {e}")
            break
    
    print("\nРезультаты вычислений:")
    print(f"{'n':<4} {'Рекурсивно':<15} {'Итерационно':<15} {'Время рекурсии (с)':<20} {'Время итерации (с)':<20}")
    print("-" * 80)
    
    for row in results:
        print(f"{row['n']:<4} {row['recursive']:<15} {row['iterative']:<15} {row['rec_time']:<20.6f} {row['it_time']:<20.6f}")
    
    n_values = [row['n'] for row in results]
    rec_values = [row['recursive'] for row in results]
    it_values = [row['iterative'] for row in results]
    rec_times = [row['rec_time'] for row in results]
    it_times = [row['it_time'] for row in results]
    
    plt.figure(figsize=(12, 6))
    
    plt.subplot(1, 2, 1)
    plt.plot(n_values, rec_values, 'bo-', label='Рекурсивно', alpha=0.7)
    plt.plot(n_values, it_values, 'ro-', label='Итерационно', alpha=0.7)
    plt.xlabel('n')
    plt.ylabel('F(n)')
    plt.title('Сравнение значений функции')
    plt.legend()
    plt.grid(True)
    
    plt.subplot(1, 2, 2)
    plt.plot(n_values, rec_times, 'bo-', label='Рекурсивно', alpha=0.7)
    plt.plot(n_values, it_times, 'ro-', label='Итерационно', alpha=0.7)
    plt.xlabel('n')
    plt.ylabel('Время (секунды)')
    plt.title('Сравнение времени вычисления')
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig('comparison_results.png', dpi=300)
    plt.show()
    
    with open('results.txt', 'w', encoding='utf-8') as f:
        f.write("Результаты вычислений функции F(n)\n")
        f.write(f"{'n':<4} {'Рекурсивно':<15} {'Итерационно':<15} {'Время рекурсии (с)':<20} {'Время итерации (с)':<20}\n")
        f.write("-" * 80 + "\n")
        for row in results:
            f.write(f"{row['n']:<4} {row['recursive']:<15} {row['iterative']:<15} {row['rec_time']:<20.6f} {row['it_time']:<20.6f}\n")
    
    print("\nРезультаты сохранены в файлы 'comparison_results.png' и 'results.txt'")

if __name__ == "__main__":
    main()