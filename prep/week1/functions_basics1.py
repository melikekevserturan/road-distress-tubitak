
#burada yazdıracağımız şeyler kodun bir parçası 

def sayhello( name ='user'):
    print('Hello ' + name)

sayhello( 'Çınar')
sayhello() # eğer bir parametre yazmazsak çalışmayabilir  
#yada yukarda parametre yerine başka bir şeyde kullanılabilir diye belirtebiliriz


def sayhello( name ='user'):
    return 'Hello ' + name

msg= sayhello( 'Çınar')  # en son ne istendiyse o yazılır en son ada yazıldığı için çıktı ada oldu 
msg = sayhello('Ada') 
print(msg)


def total(num1 ,num2):
    return num1+num2 

result= total (10,20)
result= total (15,20)
print(result)

def agecalulator(yearofbirth):
    return 2026 - yearofbirth

agemike= agecalulator(2005)
agemelisa= agecalulator(2011)
agejake= agecalulator(1983)

print( agejake, agemike, agemelisa)

def retirementcalulator(yearofbirth , name ):
    """
    DOCSTRING: It calulates your retirement age based on your birth year
     INPUT: Year of birth 
     OUTPUT: The calculated year information 
    """
    age = agecalulator(yearofbirth)
    retirement = 65 - age 
    if retirement > 0:
        print(f'you will retire in {retirement} year. ')
    else:
        print('you are already retired')

retirementcalulator( 1983, 'jake' )
retirementcalulator( 1978, 'veronica' )

print(help(retirementcalulator)) # yukarda """ ile gösterdiğimiz bilgiyi okutur ve biz ona göre fonksiyonu kullanırız 

list = [1,2,3]

print(help(list.append))



"""
başla
değişkenleri tanımla (x1,y1 ,x2,y2)
formülü oluştur d = \sqrt{(x2 - x1)\^2 + (y2 - y1)\^2} \]
bittir
"""
def distancecalculator(x1,y1,x2,y2):
    d= ((x2 - x1)**2 + (y2 - y1)**2 ) **0.5
    return d 

result= distancecalculator(505985588,865525,529586582,8956853)
print(result)


def ikinokta(x1 ,y1 ,x2 , y2):
    m= (x1 + x2)/2
    n= (y1 + y2)/2    # otamatik olarak tuple olarak döndürür ama biz bunu kendimiz de yapabiliriz
    return m,n

res=ikinokta(4 ,9 ,7 ,3)
print(res)
