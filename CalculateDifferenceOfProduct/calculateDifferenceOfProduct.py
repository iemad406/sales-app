from Calculate.cal import Calculate_
class CalculateDifferenceOfProduct_:
    def __init__(self,oldSalesValue,newSalesValue):
        self.oldSalesValue=oldSalesValue
        self.newSalesValue=newSalesValue

    def cal_(self):
        diff=self.newSalesValue - self.oldSalesValue
        message=""
        res={}
        if diff<0:
            message="The sales in descrease"
            diff*=-1
            perc=(diff / self.oldSalesValue) * 100
            res["output"] = {"message":message,"percentage":perc,"r":(diff / self.oldSalesValue)}
        elif diff==0:
            message="There is no difference"
            res["output"] = {"message":message,"percentage":diff}
        else:
            message="There is increase in sales"
            perc=(diff / self.oldSalesValue) * 100
            res["output"] = {"message":message,"percentage":perc,"r":(diff / self.oldSalesValue)}

        return res