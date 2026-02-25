import matplotlib
import time
import pygame
from pygame.locals import *
import matplotlib.backends.backend_agg as agg
import pylab
import random
import itertools
import os
matplotlib.use("Agg")
from genetic_algorithm import *


#### INITIALIZE WINDOW ####
# Create the Pygame window
window_size = (800, 400)
screen = pygame.display.set_mode(window_size)
pygame.display.set_caption("Matrix of Squares")
clock = pygame.time.Clock()




#### GLOBAL VARIABLES ####
FPS = 10
target_color = [140, 20, 60]



#### DRAW FUNCTIONS####

def draw_plot(x, y, x_label = 'Generation', y_label = 'Fitness'):
    

    fig = pylab.figure(figsize=[4, 3.6], # Inches
                       dpi=100,        # 100 dots per inch, so the resulting buffer is 400x360 pixels
                       )
    ax = fig.gca()
    # ax.plot(random_integers[:i])
    ax.plot(x, y)
    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)
    fig.subplots_adjust(left=0.15, right=0.98, top=0.98, bottom=0.15)


    canvas = agg.FigureCanvasAgg(fig)
    canvas.draw()
    renderer = canvas.get_renderer()
    raw_data = renderer.buffer_rgba()



    # window = pygame.display.set_mode((600, 400), DOUBLEBUF)
    # screen = pygame.display.get_surface()

    size = canvas.get_width_height()
    surf = pygame.image.frombuffer(raw_data, size, "RGBA")
    screen.blit(surf, (0,0))
    
    # Close the figure to prevent memory leaks
    pylab.close(fig)
    
    
def draw_squares(population):


    # Define the number of rows and columns in the matrix
    n = 5  # Change this value to set the size of the matrix (e.g., 5x5)
    
    # Define the size oqf each square and the distance between squares
    square_size = 50
    distance_between_squares = 10
    x_offset = 450
    y_offset = 50

    # Calculate the total size of the matrix
    matrix_size = n * (square_size + distance_between_squares) - distance_between_squares
    

    i=0
    # Draw the matrix of squares
    for row in range(n):
        for col in range(n):
            x = col * (square_size + distance_between_squares) + x_offset
            y = row * (square_size + distance_between_squares) + y_offset
            
            # pygame.draw.rect(screen, (0,0,0), (x-1, y-1, square_size+2, square_size+2))
            pygame.draw.rect(screen, (0,0,0), (x, y, square_size+1, square_size+1))
            
            pygame.draw.rect(screen, population[i], (x, y, square_size, square_size))
            i = i+1
        
    

def draw_text(screen, text, x_position, y_position, color=(255, 255, 255), font_size=30, font='Arial'):
    # Initialize Pygame font
    pygame.font.init()
    
    # Set the font and size
    font = pygame.font.SysFont(font, font_size)
    
    # Render the text
    text_surface = font.render(text, True, color)
    
    # Get the rectangle containing the text surface
    text_rect = text_surface.get_rect()
    
    # Set the position of the text
    text_rect.topleft = (x_position, y_position)
    
    # Blit the text onto the screen
    screen.blit(text_surface, text_rect)


def format_elapsed_time(total_seconds):
    minutes = total_seconds // 60
    seconds = total_seconds % 60
    return f"{minutes:02}:{seconds:02}"



pygame.init()
generation_counter = itertools.count(start=1)  # Start the counter at 1


# GA initialization
population = generate_random_population(population_size)
# Lists to store best fitness and generation for plotting
best_fitness_values = []
best_colors = []



# slider = Slider(50, 300, 200, screen)
# mymenu = pygame_menu.Menu('oi', 100, 100)

def save_screenshot(screen):
    """Captura e salva a tela do pygame."""
    os.makedirs("screenshots", exist_ok=True)
    timestamp = pygame.time.get_ticks()
    screenshot_filename = f"screenshots/screenshot_{timestamp}.png"
    pygame.image.save(screen, screenshot_filename)
    print(f"Screenshot saved: {screenshot_filename}")

# Main game loop
running = True
target_reached = False
start_time = time.time()
current_generation = 0
target_generation = None
target_elapsed_seconds = None
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            save_screenshot(screen)
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                save_screenshot(screen)
                running = False  # Quit the game when the 'q' key is pressed
            elif event.key == pygame.K_KP1:
                target_color[0] += 1
                print(target_color)

            # elif event.key == pygame.K_KP4:
            # elif event.key == pygame.K_KP2:
            # elif event.key == pygame.K_KP5:
            # elif event.key == pygame.K_KP3:
            # elif event.key == pygame.K_KP6:
            

    if not target_reached:
        current_generation = next(generation_counter)
        screen.fill(target_color)

        # population = sorted(population, key=calculate_fitness)
        population = sorted(population, key=lambda individual: calculate_fitness(individual, target_color))

        # population = sorted(population, key=lambda individual: calculate_fitness(individual, target_color))

        best_fitness = calculate_fitness(population[0], target_color)
        best_color = population[0]
        best_fitness_values.append(best_fitness)
        best_colors.append(best_color)

        # print(f"Generation {i}: Best fitness = {best_fitness}, Best color = {best_color}, Target = {target_color}")

        new_population = [population[0]]  # Keep the best individual
        while len(new_population) < population_size:
            parent1, parent2 = random.choices(population[:10], k=2)  # Select parents from the top 10 individuals
            child1, child2 = crossover(parent1, parent2)
            child1 = tuple(mutate(list(child1))[:3])
            child2 = tuple(mutate(list(child2))[:3])
            new_population.extend([child1, child2])

        population = new_population

        if list(best_color) == target_color:
            target_reached = True
            target_generation = current_generation
            target_elapsed_seconds = int(time.time() - start_time)
            print('Cor do melhor indivíduo igual ao fundo!!!')
    else:
        screen.fill(target_color)
        

    # Draw Methods    
    draw_plot(list(range(len(best_fitness_values))), best_fitness_values)

    # Footer background area below the plot (left side)
    pygame.draw.rect(screen, (235, 235, 235), (0, 360, 400, 40))
    
    draw_squares(population)

    if target_reached:
        footer_generation = target_generation
        footer_elapsed_seconds = target_elapsed_seconds
    else:
        footer_generation = current_generation
        footer_elapsed_seconds = int(time.time() - start_time)

    footer_text = f"Generation: {footer_generation}; Time: {format_elapsed_time(footer_elapsed_seconds)}"
    draw_text(screen, footer_text, 10, 372, color=(0, 0, 0), font_size=14, font='Courier New')

    draw_text(screen, f"Best Solution: {best_color}", 450, window_size[1]-50, font_size=15, font='Courier New')
    draw_text(screen, f'Target       : {tuple(target_color)}', 450, window_size[1]-50+15, font_size=15, font='Courier New')

    if target_reached:
        draw_text(screen, 'Alvo encontrado! Pressione Q para sair.', 450, 20, font_size=15, font='Courier New')

    pygame.display.flip()

    # controls pygame fps
    clock.tick(FPS)

pygame.quit()
