# import pygame and initialize
import pygame

# Window dimensions
WIDTH, HEIGHT = 600, 600

#VISUALIZATION POSITIONS
ROWS, COLS = 10, 10
START_POS_X, START_POS_Y = 0, 0
END_POS_X, END_POS_Y = ROWS - 1, COLS - 1
POS_X, POS_Y = START_POS_X, START_POS_Y
CELL_SIZE = WIDTH // COLS

grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

class Node:
	def __init__(self, g=0, h=0, parent=None):
		self.g = g
		self.h = h
		self.parent = parent

start_node = Node()

#A* ARRAYS
unexplored = grid
explored = grid 
explored[POS_X][POS_Y] = start_node

def 

def get_clicked_cell(pos):
	x, y = pos
	col = x // CELL_SIZE
	row = y // CELL_SIZE
	return row, col

def draw_grid(window, grid):
	for row in range(ROWS):
		for col in range(COLS):
			color = (255, 255, 255)  
			if grid[row][col] != 0:
				color = (0, 0, 0)

			if (row, col) == (START_POS_X, START_POS_Y):
				color = (0, 255, 0)  # Start position
			elif (row, col) == (END_POS_X, END_POS_Y):
				color = (255, 0, 0)  # End position

			if (row, col) == (POS_X, POS_Y):
				color = (0, 0, 255)  # Current position
			
			#grid
			pygame.draw.rect(window, color, (col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE))

			#grid lines
			pygame.draw.rect(window, (0, 0, 0), (col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)

def main():
	pygame.init()
	win = pygame.display.set_mode((WIDTH, HEIGHT))
	pygame.display.set_caption("A* Pathfinding Visualizer")

	run = True
	while run:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				run = False
			if event.type == pygame.MOUSEBUTTONDOWN:
				row, col = get_clicked_cell(pygame.mouse.get_pos())

				grid[row][col] = 1  - grid[row][col]

		win.fill((0, 0, 0))  
		draw_grid(win, grid)
		pygame.display.update()

	pygame.quit()

if __name__ == "__main__":
	main()
