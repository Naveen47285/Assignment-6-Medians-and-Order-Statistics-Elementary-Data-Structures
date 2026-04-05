class ArrayDS:
    """
    Simple array implementation using Python list
    """

    def __init__(self):
        self.data = []

    def insert(self, index, value):
        if index < 0 or index > len(self.data):
            print("Invalid index")
            return
        self.data.insert(index, value)

    def delete(self, index):
        if index < 0 or index >= len(self.data):
            print("Invalid index")
            return
        return self.data.pop(index)

    def access(self, index):
        if index < 0 or index >= len(self.data):
            print("Invalid index")
            return None
        return self.data[index]


# Matrix Example
def create_matrix(rows, cols):
    return [[0 for _ in range(cols)] for _ in range(rows)]


if __name__ == "__main__":
    arr = ArrayDS()
    arr.insert(0, 10)
    arr.insert(1, 20)
    print(arr.access(1))
    arr.delete(0)
    print(arr.data)

    matrix = create_matrix(2, 3)
    print(matrix)