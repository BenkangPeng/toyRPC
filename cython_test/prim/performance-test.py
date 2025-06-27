import primes,primes_python,primes_python_compiled
import timeit

assert primes.primes(1000) == primes_python.primes(1000)
assert primes_python.primes(1000) == primes_python_compiled.primes(1000)

# performance comparsion
print(f'{timeit.timeit('primes.primes(1000)', setup='import primes', number=100)} second')
print(f'{timeit.timeit('primes_python.primes(1000)', setup='import primes_python', number=100)} second')
print(f'{timeit.timeit('primes_python_compiled.primes(1000)', setup='import primes_python_compiled', number=100)} second')