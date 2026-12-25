class MyHashMap:

    def __init__(self):
        self.size = 1009
        self.buckets = [[] for _ in range(self.size)]

    def put(self, key: int, value: int) -> None:
        index = key % self.size
        for idx, item in enumerate(self.buckets[index]):
            if item[0] == key:
                self.buckets[index][idx] = (key, value)
                return
        
        self.buckets[index].append((key,value))
        
    
    def get(self, key: int) -> int:
        index = key % self.size

        for idx, item in enumerate(self.buckets[index]):
            if item[0] == key:
                return self.buckets[index][idx][1]
        
        return -1

    def remove(self, key: int) -> None:
        index = key % self.size

        for idx, item in enumerate(self.buckets[index]):
            if item[0] == key:
                self.buckets[index].pop(idx)
                return
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)