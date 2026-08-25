#listede oradaki adres bilgisin değiştiriyoruz

def change(n):
    n[0] = 'Madrid'

cities = ['London', 'Berlin', 'Amsterdam']
change(cities)
print(cities) #['Madrid', 'Berlin', 'Amsterdam']  #listeler mutable dir. yani değiştirilebilirler.

# yada slicing ile de yapabiliriz
cities = ['London', 'Berlin', 'Amsterdam']
n=cities[:] #slicing
n[0] = 'istanbul'
print(n)
print(cities)


def add(x,y, z=0):
    return sum((x,y,z))   # 2 parametre verirse z 0 olacak 3 parmetre verilirse verilen değer  

print(add(10,20))
print(add(10,20,30))


def add( *params ):  #buradaki tek yıldız listeler için kullanılır. yani birden fazla parametreyi tek bir parametre olarak alır.
    print(params)
    return sum((params)) 

print(add(10,20,30,50,50,10,70))



def damage(*args):
    if len(args) == 0:
        return 0
    return sum(args) / len(args)




def add(*params):
    sum=0
    print(type(params))  #buradaki params bir tuple dir. yani birden fazla parametreyi tek bir parametre olarak alır.
    for n in params:
       sum=sum+n
    
    return sum 

def displayUser(**args): #buradaki çift yıldız dictionaryler için kullanılır. yani birden fazla parametreyi tek bir parametre olarak alır.
    print(type(args))  #buradaki args bir dictionary dir. yani key ve value lardan oluşur. yani name=John gibi bir şey yazarsak args={'name':'John'} olur.
    for key,value in args.items():
        print('{} is {}'.format(key,value))  # buradaki key ve value dictionary deki key ve value ları temsil ediyor. yani name=John gibi bir şey yazarsak key=name value=John olur
# format() methodu ile string formatlama yapıyoruz. yani {} içine key ve value ları yazdırıyoruz.

displayUser(name = 'vanessa', age = 25, city = 'New York')
displayUser(name = 'Jane', age = 30, city = 'Los Angeles', phone = '123-456-7890')
displayUser(name = 'Mike', age = 21, city = 'Chicago', phone = '987-654-3210', email = 'mike@example.com')

def myFunction(a, b, *args, **kwargs):  #buradaki args ve kwargs birden fazla parametreyi tek bir parametre olarak alır. yani *args listeler için kullanılır. yani birden fazla parametreyi tek bir parametre olarak alır. **kwargs dictionaryler için kullanılır. yani birden fazla parametreyi tek bir parametre olarak alır.
    print(a)
    print(b)
    print(args)
    print(kwargs)

myFunction(10,50,0,90,8,26,78, key1= 'value1' , key2= 'value2')

"""
çıktı: 10
50
(0, 90, 8, 26, 78)
{'key1': 'value1', 'key2': 'value2'}
"""
