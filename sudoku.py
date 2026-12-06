import pygame
from sudoku_generator import generate_sudoku

WINDOW_SIZE = 600
GRID_SIZE = 540
CELL_SIZE = GRID_SIZE // 9
MARGIN = (WINDOW_SIZE - GRID_SIZE) // 2


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
    pygame.display.set_caption("Sudoku")
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((255, 255, 255))
        for index in range(10):
            position = MARGIN + index * CELL_SIZE
            width = 4 if index % 3 == 0 else 1
            pygame.draw.line(
                screen,
                (40, 40, 40),
                (position, MARGIN),
                (position, MARGIN + GRID_SIZE),
                width,
            )
            pygame.draw.line(
                screen,
                (40, 40, 40),
                (MARGIN, position),
                (MARGIN + GRID_SIZE, position),
                width,
            )

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


class Cell: #This is the class for the cells
    def __init__(self, value, row, col, screen):
        self.value = value
        self.row = row
        self.col = col
        self.screen = screen

        self.sketched_value = 0
        self.selected = False
        self.fixed = value != 0

    def set_cell_value(self, value):
        if not self.fixed:
            self.value = value

    def set_sketched_value(self, value):
        if not self.fixed:
            self.sketched_value = value

    def draw(self): #Im leaving this to you Nicholas because it seems like a image thing - Marques
        pass

# this is the recomend class board, thought it might be helpful along with cell
class Board:
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        self.selected = None

        if difficulty == "easy":
            removed = 30
        elif difficulty == "medium":
            removed = 40
        elif difficulty == "hard":
            removed = 50
        else:
            raise ValueError("Invalid difficulty")

        self.board = generate_sudoku(9, removed)
        self.original_board = []
        self.cells = []

        for row in self.board:
            self.original_board.append(row.copy())

        #this makes the 2d array
        for row in range(9):
            cell_row = []
            for col in range(9):
                cell = Cell(self.board[row][col], row, col, screen)
                cell_row.append(cell)
            self.cells.append(cell_row)

    def draw(self): #leaving this to you Nichoolas
        pass

    def select(self, row, col):
        if not (0 <= row < 9 and 0 <= col < 9):
            return

        if self.selected is not None:
            old_row, old_col = self.selected
            self.cells[old_row][old_col].selected = False

        self.selected = (row, col)
        self.cells[row][col].selected = True

    def click(self, x, y):
        #makes sure the click is in the grid
        if MARGIN <= x < MARGIN + GRID_SIZE and MARGIN <= y < MARGIN + GRID_SIZE:
            row = (y - MARGIN) // CELL_SIZE
            col = (x - MARGIN) // CELL_SIZE

            return (row, col)
        else:
            return None

    def clear(self):
        #Checks to see if a cell is selected
        if self.selected is None:
            return

        row, col = self.selected
        cell = self.cells[row][col]

        #Clears cells that weren't gen'ed
        if not cell.fixed:
            cell.set_cell_value(0)
            cell.set_sketched_value(0)
            self.update_board()

    def sketch(self, value):
        if self.selected is None:
            return
        row, col = self.selected
        cell = self.cells[row][col]

        #sketches a number into a valid cell
        if not cell.fixed and 1 <= value <= 9:
            cell.set_sketched_value(value)

    def place_number(self, value):
        if self.selected is None:
            return

        row, col = self.selected
        cell = self.cells[row][col]

        #puts a number in a valid cell
        if not cell.fixed and 1 <= value <= 9:
            cell.set_cell_value(value)
            cell.set_sketched_value(0)
            self.update_board()

    def reset_to_original(self):
        for row in range(9):
            for col in range(9):
                cell = self.cells[row][col]
                cell.value = self.original_board[row][col]
                cell.sketched_value = 0
                cell.selected = False
        self.selected = None
        self.update_board()

    def is_full(self):
        #Checks for empty cells
        for row in range(9):
            for col in range(9):
                if self.cells[row][col].value == 0:
                    return False
        return True

    def update_board(self):
        for row in range(9):
            for col in range(9):
                self.board[row][col] = self.cells[row][col].value

    def find_empty(self):
        #Find the first empty cell
        for row in range(9):
            for col in range(9):
                if self.cells[row][col].value == 0:
                    return (row, col)
        return None

    def check_board(self):
        #force updates the board
        self.update_board()
        #Checks to see if the board is fully solved
        if not self.is_full():
            return False
        valid_numbers = set(range(1, 10))

        #checks every row
        for row in self.board:
            if set(row) != valid_numbers:
                return False

        #checks every column
        for col in range(9):
            column = []
            for row in range(9):
                column.append(self.board[row][col])
            if set(column) != valid_numbers:
                return False

        #checks every 3x3 box
        for row_start in range(0, 9, 3):
            for col_start in range(0, 9, 3):
                box = []
                for row in range(row_start, row_start + 3):
                    for col in range(col_start, col_start + 3):
                        box.append(self.board[row][col])
                if set(box) != valid_numbers:
                    return False

        # All Sudoku rules have been satisfied, AKA THEY WIN!!!!!!!
        return True


if __name__ == "__main__":
    main()

#LINE 66: Draw still needs to be implement for the cell class
#Line 95 - 100: Creates the 2d array