# factorial of 5
n = 5
result = 1
loop:
t1 = n <= 1
if t1 goto end
result = result * n
n = n - 1
goto loop
end:
print result
