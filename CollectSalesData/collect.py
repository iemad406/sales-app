from Store.store import StoreSalesData
class CollectData:
    def __init__(self,numberOfProducts):
        self.numberOfProducts=numberOfProducts

    def coleect_(self):
        try:
            salesData_={}
            myList=[]
            for i in range(self.numberOfProducts):
                print(f"Please enter name of product{i+1}")
                name=input("Enter the name:")
                print(f"Please enter price of product{i+1}")
                price=int(input("Enter the price:"))
                sales_data=(name,price)
                SSD=StoreSalesData(myList,sales_data)
                SSD.store()
            salesData_['info']=myList
            return salesData_
        except KeyboardInterrupt as e:
            return e
