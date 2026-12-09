# Week 1.5, Session 2: Task 5

class Dataset:
    """
    A numeric dataset, loaded from a file.
    """

    def __init__(self, filename=None):
        """
        Creates a Dataset containing data from the specified file.

        If no file is specified, an empty Dataset is created.
        """
        self.data = []
        if filename:
            self.load_data(filename)

    def load_data(self, filename):
        """
        Loads data from the specified file into this Dataset.

        Any existing data will be deleted.
        """
        self.data = []
        file = open(filename, "r")
        for line in file:
            self.data.append(float(line))
        file.close()
        return self.data

    def __len__(self):
        """
        Returns the size of this Dataset.
        """
        return len(self.data)

    def __getitem__(self, index):
        """
        Returns the value at the specified position in this Dataset.
        """
        return self.data[index]

    def mean(self):
        """
        Returns the arithmetic mean of the values in this Dataset.
        """
        if len(self.data) == 0:
            return 0
        else:
            return sum(self.data) / len(self.data)

    def median(self):
        """
        Returns the median of the values in this Dataset.
        """
        sorted_data = sorted(self.data)
        median = len(sorted_data) // 2
        if len(sorted_data) % 2 == 0:
            return (sorted_data[median - 1] + sorted_data[median]) / 2
        else:
            return sorted_data[median]

test_dataset = Dataset("test_data.txt")
print(len(test_dataset))
print(test_dataset[1])
print(test_dataset.mean(), test_dataset.median())
