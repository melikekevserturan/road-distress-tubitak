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
