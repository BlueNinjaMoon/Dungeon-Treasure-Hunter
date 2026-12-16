class Space:
    def __init__(self):
        """
        Initialize the instance variables. 
        """
        self.is_wall = False
        self.objects = []

    def get_symbol(self):
        """
        Return # if the space is a wall; otherwise return .
        """
        if self.is_wall:
            return "#"
        else:
            return "."

class Dungeon(Space):
    def __init__(self,width,height):
        """
        Store dimensions and construct the grid. Assume positive integer dimensions.
        """
        super().__init__()
        self.width = width
        self.height = height
        self.grid = [self.objects]

    def is_valid_position(self,x,y):
        """
        Return True only for coordinates inside the grid.
        """
        pass

    def get_space(self,x,y):
        """
        Return the Space at the coordinates, or None if invalid. 
        """
        pass
    
    def set_wall(self,x,y):
        """
        Set is_wall to True for a valid space. Return True on success or False if invalid.
        """
        pass
    
    def display(self):
        """
        Print each row using each Space object's get_symbol() method. 
        """
        



def main():
    dugeon = Dungeon(10,10)
    dugeon.display()

if __name__ == "__main__":
    main()