class ParkingSystem:
    def __init__(self, big: int, medium: int, small: int):
        self.c=[0,big,medium,small]
    def addCar(self, carType: int) -> bool:
        if self.c[carType]>0:
            self.c[carType]-=1; return True
        return False
