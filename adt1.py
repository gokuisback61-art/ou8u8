class date:
    def __init__(self,a,b,c):
        self.d=a
        self.m=b
        self.y=c
    def day(self):
        print("day:",self.d)
    def month(self):
        print("month:",self.m)
    def year(self):
        print("year:",self.y)
    def monthName(self):
        months=["jan","feb","mar","apr","may","june","july","aug","sept","oct","nov","dec"]
        print("Month:",months[self.m-1])
    def isLeapyear(self):
        if(self.y%400==0) or (self.y%4==0 and self.y%100!=0):
            print("leap year")
        else:
            print("not leap year")
d1=date(11,11,2001)
d1.day()
d1.month()
d1.year()
d1.monthName()
d1.isLeapyear()