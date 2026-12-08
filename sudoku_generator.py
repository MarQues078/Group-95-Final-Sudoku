import math
import random
import pygame

WINDOW_SIZE = 600
WINDOW_HEIGHT = 650
GRID_SIZE = 540
CELL_SIZE = GRID_SIZE // 9
MARGIN = (WINDOW_SIZE - GRID_SIZE) // 2

"""
This was adapted from a GeeksforGeeks article "Program for Sudoku Generator" by Aarti_Rathi and Ankur Trisal
https://www.geeksforgeeks.org/program-sudoku-generator/

"""

class SudokuGenerator:
    '''
	create a sudoku board - initialize class variables and set up the 2D board
	This should initialize:
	self.row_length		- the length of each row
	self.removed_cells	- the total number of cells to be removed
	self.board			- a 2D list of ints to represent the board
	self.box_length		- the square root of row_length

	Parameters:
    row_length is the number of rows/columns of the board (always 9 for this project)
    removed_cells is an integer value - the number of cells to be removed

	Return:
	None
    '''
    def __init__(self, row_length, removed_cells):
        self.row_length = row_length
        self.removed_cells = removed_cells
        self.board = [[0 for i in range(row_length)] for j in range(row_length)]
        self.box_length = int(math.sqrt(row_length))

    '''
	Returns a 2D python list of numbers which represents the board

	Parameters: None
	Return: list[list]
    '''
    def get_board(self):
        return self.board

    '''
	Displays the board to the console
    This is not strictly required, but it may be useful for debugging purposes

	Parameters: None
	Return: None
    '''
    def print_board(self):
        print(self.get_board())

    '''
	Determines if num is contained in the specified row (horizontal) of the board
    If num is already in the specified row, return False. Otherwise, return True

	Parameters:
	row is the index of the row we are checking
	num is the value we are looking for in the row
	
	Return: boolean
    '''
    def valid_in_row(self, row, num):
        if num in self.board[row]:
            return False
        return True

    '''
	Determines if num is contained in the specified column (vertical) of the board
    If num is already in the specified col, return False. Otherwise, return True

	Parameters:
	col is the index of the column we are checking
	num is the value we are looking for in the column
	
	Return: boolean
    '''
    def valid_in_col(self, col, num):
        for row in self.board:
            if num == row[col]:
                return False
        return True

    '''
	Determines if num is contained in the 3x3 box specified on the board
    If num is in the specified box starting at (row_start, col_start), return False.
    Otherwise, return True

	Parameters:
	row_start and col_start are the starting indices of the box to check
	i.e. the box is from (row_start, col_start) to (row_start+2, col_start+2)
	num is the value we are looking for in the box

	Return: boolean
    '''
    def valid_in_box(self, row_start, col_start, num):
        for row in range(row_start,row_start+3):
            for col in range(col_start,col_start+3):
                if self.board[row][col] == num:
                    return False
        return True
    
    '''
    Determines if it is valid to enter num at (row, col) in the board
    This is done by checking that num is unused in the appropriate, row, column, and box

	Parameters:
	row and col are the row index and col index of the cell to check in the board
	num is the value to test if it is safe to enter in this cell

	Return: boolean
    '''
    def is_valid(self, row, col, num):
        if self.valid_in_row(row, num) and self.valid_in_col(col, num):
            row_start = row
            while row_start % self.box_length != 0:
                row_start -= 1
            col_start = col
            while col_start % self.box_length != 0:
                col_start -= 1
            if self.valid_in_box(row_start, col_start, num):
                return True
        return False

    '''
    Fills the specified 3x3 box with values
    For each position, generates a random digit which has not yet been used in the box

	Parameters:
	row_start and col_start are the starting indices of the box to check
	i.e. the box is from (row_start, col_start) to (row_start+2, col_start+2)

	Return: None
    '''
    def fill_box(self, row_start, col_start):
        unused_in_box = self.is_valid
        for row in range(row_start, row_start+3):
            for col in range(col_start, col_start+3):
                val = random.randint(1, 9)
                while not unused_in_box(row, col, val):
                    val = random.randint(1,9)
                self.board[row][col] = val

    '''
    Fills the three boxes along the main diagonal of the board
    These are the boxes which start at (0,0), (3,3), and (6,6)

	Parameters: None
	Return: None
    '''
    def fill_diagonal(self):
        for start in range(0, self.row_length, 3):
            self.fill_box(start, start)

    '''
    DO NOT CHANGE
    Provided for students
    Fills the remaining cells of the board
    Should be called after the diagonal boxes have been filled
	
	Parameters:
	row, col specify the coordinates of the first empty (0) cell

	Return:
	boolean (whether or not we could solve the board)
    '''
    def fill_remaining(self, row, col):
        if (col >= self.row_length and row < self.row_length - 1):
            row += 1
            col = 0
        if row >= self.row_length and col >= self.row_length:
            return True
        if row < self.box_length:
            if col < self.box_length:
                col = self.box_length
        elif row < self.row_length - self.box_length:
            if col == int(row // self.box_length * self.box_length):
                col += self.box_length
        else:
            if col == self.row_length - self.box_length:
                row += 1
                col = 0
                if row >= self.row_length:
                    return True
        
        for num in range(1, self.row_length + 1):
            if self.is_valid(row, col, num):
                self.board[row][col] = num
                if self.fill_remaining(row, col + 1):
                    return True
                self.board[row][col] = 0
        return False

    '''
    DO NOT CHANGE
    Provided for students
    Constructs a solution by calling fill_diagonal and fill_remaining

	Parameters: None
	Return: None
    '''
    def fill_values(self):
        self.fill_diagonal()
        self.fill_remaining(0, self.box_length)

    '''
    Removes the appropriate number of cells from the board
    This is done by setting some values to 0
    Should be called after the entire solution has been constructed
    i.e. after fill_values has been called
    
    NOTE: Be careful not to 'remove' the same cell multiple times
    i.e. if a cell is already 0, it cannot be removed again

	Parameters: None
	Return: None
    '''
    def remove_cells(self):
        for cell in range(0, self.removed_cells):
            row = random.randint(0,8)
            col = random.randint(0, 8)
            cell_val = self.board[row][col]
            while cell_val == 0:
                row = random.randint(0, 8)
                col = random.randint(0, 8)
                cell_val = self.board[row][col]
            self.board[row][col] = 0

'''
DO NOT CHANGE
Provided for students
Given a number of rows and number of cells to remove, this function:
1. creates a SudokuGenerator
2. fills its values and saves this as the solved state
3. removes the appropriate number of cells
4. returns the representative 2D Python Lists of the board and solution

Parameters:
size is the number of rows/columns of the board (9 for this project)
removed is the number of cells to clear (set to 0)

Return: list[list] (a 2D Python list to represent the board)
'''
def generate_sudoku(size, removed):
    sudoku = SudokuGenerator(size, removed)
    sudoku.fill_values()
    board = sudoku.get_board()
    sudoku.remove_cells()
    board = sudoku.get_board()
    return board


class Cell:
    _value_font = None
    _sketch_font = None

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

    def draw(self):
        x = MARGIN + self.col * CELL_SIZE
        y = MARGIN + self.row * CELL_SIZE
        background = (255, 235, 150) if self.selected else (255, 255, 255)
        pygame.draw.rect(self.screen, background, (x, y, CELL_SIZE, CELL_SIZE))

        if self.value:
            if Cell._value_font is None:
                Cell._value_font = pygame.font.Font(None, int(CELL_SIZE * 0.65))
            color = (25, 25, 25) if self.fixed else (35, 75, 170)
            text = Cell._value_font.render(str(self.value), True, color)
        elif self.sketched_value:
            if Cell._sketch_font is None:
                Cell._sketch_font = pygame.font.Font(None, int(CELL_SIZE * 0.35))
            text = Cell._sketch_font.render(str(self.sketched_value), True, (120, 120, 120))
        else:
            return

        text_rect = text.get_rect(center=(x + CELL_SIZE // 2, y + CELL_SIZE // 2))
        self.screen.blit(text, text_rect)


class Board:
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        self.selected = None

        removed_by_difficulty = {"easy": 30, "medium": 40, "hard": 50}
        if difficulty not in removed_by_difficulty:
            raise ValueError("Invalid difficulty")

        removed = removed_by_difficulty[difficulty]
        self.board = generate_sudoku(9, removed)
        self.original_board = [row.copy() for row in self.board]
        self.cells = []

        for row in range(9):
            cell_row = []
            for col in range(9):
                cell_row.append(Cell(self.board[row][col], row, col, screen))
            self.cells.append(cell_row)

    def draw(self):
        for row in self.cells:
            for cell in row:
                cell.draw()

        for index in range(10):
            position = MARGIN + index * CELL_SIZE
            width = 4 if index % 3 == 0 else 1
            pygame.draw.line(self.screen, (40, 40, 40), (position, MARGIN), (position, MARGIN + GRID_SIZE), width)
            pygame.draw.line(self.screen, (40, 40, 40), (MARGIN, position), (MARGIN + GRID_SIZE, position), width)

    def select(self, row, col):
        if not (0 <= row < 9 and 0 <= col < 9):
            return
        if self.cells[row][col].fixed:
            if self.selected is not None:
                old_row, old_col = self.selected
                self.cells[old_row][old_col].selected = False
            self.selected = None
            return
        if self.selected is not None:
            old_row, old_col = self.selected
            self.cells[old_row][old_col].selected = False
        self.selected = (row, col)
        self.cells[row][col].selected = True

    def click(self, x, y):
        if MARGIN <= x < MARGIN + GRID_SIZE and MARGIN <= y < MARGIN + GRID_SIZE:
            return ((y - MARGIN) // CELL_SIZE, (x - MARGIN) // CELL_SIZE)
        return None

    def clear(self):
        if self.selected is None:
            return
        row, col = self.selected
        cell = self.cells[row][col]
        if not cell.fixed:
            cell.set_cell_value(0)
            cell.set_sketched_value(0)
            self.update_board()

    def sketch(self, value):
        if self.selected is None:
            return
        row, col = self.selected
        cell = self.cells[row][col]
        if not cell.fixed and 1 <= value <= 9:
            cell.set_sketched_value(value)

    def place_number(self, value):
        if self.selected is None:
            return
        row, col = self.selected
        cell = self.cells[row][col]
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
        return all(cell.value != 0 for row in self.cells for cell in row)

    def update_board(self):
        for row in range(9):
            for col in range(9):
                self.board[row][col] = self.cells[row][col].value

    def find_empty(self):
        for row in range(9):
            for col in range(9):
                if self.cells[row][col].value == 0:
                    return (row, col)
        return None

    def check_board(self):
        self.update_board()
        if not self.is_full():
            return False

        valid_numbers = set(range(1, 10))
        for row in self.board:
            if set(row) != valid_numbers:
                return False
        for col in range(9):
            if {self.board[row][col] for row in range(9)} != valid_numbers:
                return False
        for row_start in range(0, 9, 3):
            for col_start in range(0, 9, 3):
                box = {
                    self.board[row][col]
                    for row in range(row_start, row_start + 3)
                    for col in range(col_start, col_start + 3)
                }
                if box != valid_numbers:
                    return False
        return True


class Button:
    def __init__(self, x, y, width, height, text):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text

    def draw(self, screen):
        pygame.draw.rect(screen, (220, 220, 220), self.rect)
        pygame.draw.rect(screen, (40, 40, 40), self.rect, 2)
        font = pygame.font.Font(None, 28)
        text = font.render(self.text, True, (40, 40, 40))
        text_rect = text.get_rect(center=self.rect.center)
        screen.blit(text, text_rect)

    def is_clicked(self, position):
        return self.rect.collidepoint(position)


def draw_start_screen(screen):
    screen.fill((245, 245, 245))
    title_font = pygame.font.Font(None, 64)
    title = title_font.render("Sudoku", True, (40, 40, 40))
    screen.blit(title, title.get_rect(center=(WINDOW_SIZE // 2, 150)))

    subtitle_font = pygame.font.Font(None, 32)
    subtitle = subtitle_font.render("Choose difficulty", True, (80, 80, 80))
    screen.blit(subtitle, subtitle.get_rect(center=(WINDOW_SIZE // 2, 220)))


def draw_win_screen(screen):
    screen.fill((245, 245, 245))
    title_font = pygame.font.Font(None, 64)
    title = title_font.render("You Win!", True, (40, 120, 70))
    screen.blit(title, title.get_rect(center=(WINDOW_SIZE // 2, 220)))

    message_font = pygame.font.Font(None, 32)
    message = message_font.render("You solved the Sudoku correctly.", True, (80, 80, 80))
    screen.blit(message, message.get_rect(center=(WINDOW_SIZE // 2, 280)))


def draw_try_again_screen(screen):
    screen.fill((245, 245, 245))
    title_font = pygame.font.Font(None, 64)
    title = title_font.render("Try Again", True, (170, 70, 50))
    screen.blit(title, title.get_rect(center=(WINDOW_SIZE // 2, 220)))

    message_font = pygame.font.Font(None, 32)
    message = message_font.render("The completed puzzle is not correct.", True, (80, 80, 80))
    screen.blit(message, message.get_rect(center=(WINDOW_SIZE // 2, 280)))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_HEIGHT))
    pygame.display.set_caption("Sudoku")
    clock = pygame.time.Clock()

    difficulty_buttons = {
        "easy": Button(200, 280, 200, 60, "Easy"),
        "medium": Button(200, 360, 200, 60, "Medium"),
        "hard": Button(200, 440, 200, 60, "Hard"),
    }
    reset_button = Button(30, 585, 160, 45, "Reset")
    restart_button = Button(220, 585, 160, 45, "Restart")
    exit_button = Button(410, 585, 160, 45, "Exit")
    play_again_button = Button(140, 360, 140, 55, "Play Again")
    try_again_button = Button(140, 360, 140, 55, "Try Again")
    win_exit_button = Button(320, 360, 140, 55, "Exit")

    board = None
    end_state = None
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                position = event.pos

                if board is None:
                    for difficulty, button in difficulty_buttons.items():
                        if button.is_clicked(position):
                            board = Board(GRID_SIZE, GRID_SIZE, screen, difficulty)
                            break
                elif end_state == "won":
                    if play_again_button.is_clicked(position):
                        board = None
                        end_state = None
                    elif win_exit_button.is_clicked(position):
                        running = False
                elif end_state == "wrong":
                    if try_again_button.is_clicked(position):
                        end_state = None
                    elif win_exit_button.is_clicked(position):
                        running = False
                else:
                    cell_position = board.click(*position)
                    if cell_position is not None:
                        row, col = cell_position
                        board.select(row, col)

                    if reset_button.is_clicked(position):
                        board.reset_to_original()
                    elif restart_button.is_clicked(position):
                        board = None
                    elif exit_button.is_clicked(position):
                        running = False

            elif event.type == pygame.KEYDOWN and board is not None and end_state is None:
                if pygame.K_1 <= event.key <= pygame.K_9:
                    board.place_number(event.key - pygame.K_0)
                    if board.is_full():
                        end_state = "won" if board.check_board() else "wrong"
                elif event.key in (pygame.K_BACKSPACE, pygame.K_DELETE):
                    board.clear()

        if board is None:
            draw_start_screen(screen)
            for button in difficulty_buttons.values():
                button.draw(screen)
        elif end_state == "won":
            draw_win_screen(screen)
            play_again_button.draw(screen)
            win_exit_button.draw(screen)
        elif end_state == "wrong":
            draw_try_again_screen(screen)
            try_again_button.draw(screen)
            win_exit_button.draw(screen)
        else:
            screen.fill((255, 255, 255))
            board.draw()
            reset_button.draw(screen)
            restart_button.draw(screen)
            exit_button.draw(screen)

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


if __name__ == "__main__":
    main()
