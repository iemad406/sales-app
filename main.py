from CollectSalesData.collect import CollectData
from CalculatePercentageOfDifference.calculateDifference import CalculatePercentageOfDifference_
from CalculateDifferenceOfProduct.calculateDifferenceOfProduct import CalculateDifferenceOfProduct_
if __name__ == "__main__":
    numberOfProducts=int(input("Enter number of products:"))
    c=CollectData(numberOfProducts)
    res=c.coleect_()
    print("*"*20)
    CPOD=CalculatePercentageOfDifference_(res,'info')
    print(CPOD.cal_())
    CDOP=CalculateDifferenceOfProduct_(10000,5000)
    print(CDOP.cal_())  