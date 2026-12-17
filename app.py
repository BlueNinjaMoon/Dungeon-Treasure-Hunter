class Space:
    """
    Represent a space within the dungeon.
    """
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
        return "#" if self.is_wall else "."

class Dungeon:
    """
    Store and display a two-dimensional grid of spaces.
    """
    def __init__(self, width, height):
        """
        Store dimensions and construct the grid. Assume positive integer dimensions.
        """
        self.width = width
        self.height = height
        self.grid = [[Space() for _ in range(width)] for _ in range(height)]

    def is_valid_position(self, x, y):
        """
        Return True only for coordinates inside the grid. 
        """
        return 0 <= x < self.width and 0 <= y < self.height

    def get_space(self, x, y):
        """
        Return the Space at the coordinates, or None if invalid.
        """
        if not self.is_valid_position(x, y):
            return None
        return self.grid[y][x]

    def set_wall(self, x, y):
        """
        Set is_wall to True for a valid space. Return True on success or False if invalid.
        """
        space = self.get_space(x, y)
        if space is None:
            return False
        space.is_wall = True
        return True

    def display(self):
        """
        Print each row using each Space object's get_symbol() method. 
        """
        for row in self.grid:
            print(" ".join(space.get_symbol() for space in row))

def main():
    """
    Construct and display a dungeon (10 by 10).
    """
    dungeon = Dungeon(10, 10)

    for x in range(dungeon.width):
        dungeon.set_wall(x, 0)
        dungeon.set_wall(x, dungeon.height - 1)
    for y in range(dungeon.height):
        dungeon.set_wall(0, y)
        dungeon.set_wall(dungeon.width - 1, y)

    for x, y in [(2, 2), (3, 2), (5, 3), (5, 4), (3, 6), (4, 6)]:
        dungeon.set_wall(x, y)

    dungeon.display()

if __name__ == "__main__":
    main()
