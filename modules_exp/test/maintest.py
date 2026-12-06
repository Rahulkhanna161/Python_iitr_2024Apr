import os
import sys

# Make modules_exp/src importable no matter which directory this is run from.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

from lib.mymath import fact, fib

fib(45)
print(fact(10))
