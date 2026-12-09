from Calculate.cal import Calculate_
class CalculatePercentageOfDifference_(Calculate_):
    def __init__(self, data,key):
        self.data=data
        self.key=key
    def cal_(self):
        res=self.data[self.key]
        output={}
        for i in range(len(res)-1):
            pro1,pro2=res[i],res[i+1]
            diff=pro1[1]-pro2[1]
            message=""
            r=-1
            if diff<0:
                message=f"Decrease in sales between {pro1[0]} and {pro2[0]}"
                diff*=-1
                r=diff / pro1[1]
                perc=r*100
                output[f"{pro1[0]}-{pro2[0]}"]={'message':message,'percentage':perc}
            elif diff==0:
                message=f"There is no difference between {pro1[0]} and {pro2[0]}"
                output[f"{pro1[0]}-{pro2[0]}"]={'message':message,'percentage':diff}
            else:
                message=f"Increase in sales between {pro1[0]} and {pro2[0]}"
                r=diff / pro1[1]
                perc=r*100
                output[f"{pro1[0]}-{pro2[0]}"]={'message':message,'percentage':perc}
        return output