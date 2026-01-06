from core.utils_types import TasMin


t = TasMin()
t.add(5)
t.add(6)
t.add(3)
t.add(9)
t.add(50)
print(t.tas)
a = t.pop()
print(a, t.tas)
