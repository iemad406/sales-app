class StoreSalesData:
    def __init__(self,data,value):
        self.value=value
        self.data=data

    def store(self):
        self.data.append(self.value)
                    