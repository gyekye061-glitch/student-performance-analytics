student = {  
    "Name": "Emmanuel",
    "age": 21,
    "course": "mathematics"
}  #dict
print(student["Name"])
print(student["age"])
print(student["course"])
boss = ("Emmanuel", 21, "mathematics") #tuple
print(boss[1])
  #type
person = "Ama"
print(type(person))
isinstance(person, (int, float)) #False
name = 'Alice'
print(name)
print(type(name))
#ISINSTANCE FUNCTION
is_student = True
print(is_student)
print(isinstance(is_student, bool))
#STRING
quote = "She said, \"HELLO\""
print(quote)
my_str = "Hello World"   #LEN function
print(len(my_str))
you = 'REGINA'  #STRING CONCATENATION
me = 'GYEKYE'
print(you+' '+me)
am = 'Regina'  #STRING INTERPOLATION
an = 21
am_and_an = F'My girlfriend, {am} is {an} years old'
print(am_and_an)
her = "AMA"     # CHANGE ALPHABELTS
lowercase_her = her.lower()
print(lowercase_her)