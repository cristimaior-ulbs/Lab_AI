a=5
b=6
#input(c)
type(b)
print(a**b)
print(f"Produsul este : {a*b}")
msg = "Hello Python"
print(msg[:2])
user = input()
password = "password123"
# if user == password: #Test
#     print("Parola corecta este")
# else: 
password = '*' * len(password)
print(f"Parola pentru userul {user} este {password}")
picture = [
    [0,0,0,1,0,0,0],
    [0,0,1,1,1,0,0],
    [0,1,1,1,1,1,0],
    [1,1,1,1,1,1,1],
    [0,0,0,1,0,0,0],
    [0,0,0,1,0,0,0]]
unsorted_array = [12,5,2,9,10,6,5,2]
#unsorted_array.sort()
print(unsorted_array)
print(sorted(unsorted_array))
print(unsorted_array)
tuplu = (1,2,'3')
#tuplu[0] = 5
print(list(tuplu)) #imutabil
unsorted_array[-1] = 7
print(tuple(unsorted_array))
c,d,e = tuplu
print(f"{c} , {d} , {e} , {type(e)}")
my_set = set()
my_set.add(1)
my_set.add(100)
my_set.add(200)
my_set.add(1)
print(my_set)
my_set = set(unsorted_array)
print(my_set)
dictionary = {'name' : 'John Doe', 'age': 25, 'magic_power': False}
dictionary1 = {(1,2,3):5} #merge
#dictionary1 = {[1,2,3]:5} #nu merge
print(dictionary1)