store=['books','pen','pencil','notes','pages']
def Find_item():
    Find_item=input('enter your searching item :')
    print('you have left ',store.count(Find_item),Find_item)
def Add_item():
    Add_item=input('enter the adding item :')
    store.insert(0,Add_item)
    print('you have add ',store.count(Add_item))
def Sell_item():
    Sell_item=input('enter the selling item :')
    store.remove(Sell_item)
    print('you have sell ',store.count(Sell_item))
print('*** welcome to the store ***')
while True:
    print('enter for finding_item : f')
    print('enter for Add_item : a ')
    print('enter for Sell_item : s ')
    opption=input('chose in opption f,a, s :')
    if opption == 'f':
        Find_item()
    elif opption == 'a':
        Add_item()
    elif opption == 's':
        Sell_item()
    elif opption == 'exit':
        break
print('shoping done')


