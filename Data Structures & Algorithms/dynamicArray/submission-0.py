class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.arr = [0]* capacity


    def get(self, i: int) -> int: #return what is at index i
        return self.arr[i]


    def set(self, i: int, n: int) -> None: #replace value at index i with "n"
        self.arr[i] = n


    def pushback(self, n: int) -> None: #put this give number at the end of the array
        #resize if full
        if self.size == self.capacity: #check if the array is full
            self.resize() #if array is full then resize it 
        
        self.arr[self.size] = n #put number at the end
        self.size += 1 #because we added one item


    def popback(self) -> int: #remove and return last item
        val = self.arr[self.size -1] #save last value
        self.size -= 1 # we jsut reduce the size so that it counts as removing the last value
        return val
 

    def resize(self) -> None: #only works when the array is full 
        self.capacity *=2 #double the array
        new_arr = [0]*self.capacity

        #copy elements back to the new one 
        for i in range(self.size):
            new_arr[i] = self.arr[i]
        
        self.arr = new_arr


    def getSize(self) -> int: #to just find the number of items in array
        return self.size
        
    
    def getCapacity(self) -> int: #to find the most number of items possible in the array
        return self.capacity
