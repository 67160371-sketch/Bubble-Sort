class BubbleSorter:
    """
    A class to perform Bubble Sort on a list of numbers.
    """
    def __init__(self, data_list):
        """
        Constructor to initialize the data list.
        """
        
        self.data = data_list[:] 

    def display(self):
        """
        Method to display the current data list.
        """
        print(f"Current data: {self.data}")

    def sort(self):
        """
        Method to sort the data using the Bubble Sort algorithm,
        displaying the list after each round (pass).
        """
        n = len(self.data)
        
        for i in range(n):
            swapped = False 
  
            for j in range(0, n - i - 1):
                
                if self.data[j] > self.data[j + 1]:
                    self.data[j], self.data[j + 1] = self.data[j + 1], self.data[j]
                    swapped = True
            
            print(f"After round {i + 1}: {self.data}")
            
            if not swapped:
                break

if __name__ == "__main__":

    nums = [64, 34, 25, 12, 22, 11, 90]
    
    sorter = BubbleSorter(nums)
    
    print("Before sorting:")
    sorter.display()
    
    sorter.sort()

    print("\nAfter sorting:")
    sorter.display()