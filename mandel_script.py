import pygame
import time

pygame.init()

WIDTH, HEIGHT = 800, 800
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('MandelBrot')
pixels = pygame.surfarray.array3d(window)

max_iter = 100
start = time.perf_counter()

cord_x, cord_y = 0, 0
size = 4
prev_size = 4
prev_cord_x, prev_cord_y = 0, 0

font = pygame.font.SysFont("Calibri", 36)
text_surface = font.render("Loading...", True, (255, 255, 255))

def loading_screen():
    window.fill((10, 10, 10))
    window.blit(text_surface, (50, 50))
    draw_axis()
    pygame.display.flip()


def render(cord_x=None, cord_y=None, size=None):
    global prev_size
    global prev_cord_x
    global prev_cord_y

    if size is not None:
        prev_cord_x, prev_cord_y = cord_x, cord_y
        prev_size = size

    loading_screen()
        

    start = time.perf_counter()
    for x in range(pixels.shape[0]):
        for y in range(pixels.shape[1]):

            if size==None: #first load
                a = ((x - WIDTH/2) * 4 / WIDTH)
                b = ((y- WIDTH/2) * 4 / WIDTH)
            else:
                a = ((x) * size / WIDTH) + cord_x
                b = ((y) * size / WIDTH) + cord_y
            
            c = complex(a, b)
            z = 0

            for i in range(max_iter):
                if abs(z) > 2:
                    pixels[x, y] = [i, 10, 10]
                    break

                z = z*z + c
                
                
            else:
                pixels[x, y] = [255, 255, 255]
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()

    print(f"load_time:{(time.perf_counter() - start):.2f}s")

def draw_axis():
    global cord_x
    global cord_y
    global prev_cord_x
    global prev_cord_y
    global prev_size
    global size

    #magic calculations no idea how this works
    axis_px = (-10-prev_cord_x) * WIDTH/prev_size
    axis_py = (0-prev_cord_y) * WIDTH/prev_size

    axis_px1 = (0-prev_cord_x) * WIDTH/prev_size
    axis_py1 = (-10-prev_cord_y) * WIDTH/prev_size
    
    if size==4: #first load
        pygame.draw.line(window, (255, 0, 0),(axis_px, axis_py+WIDTH/2), (-axis_px, axis_py+WIDTH/2), 1)
        pygame.draw.line(window, (255, 0, 0),(axis_px1+WIDTH/2, axis_py1), (axis_px1+WIDTH/2, -axis_py1), 1)
    else:
        if abs(axis_py)<WIDTH:
            pygame.draw.line(window, (255, 0, 0),(axis_px, axis_py), (-axis_px, axis_py), 1)
        if abs(axis_px1)<WIDTH:
            pygame.draw.line(window, (255, 0, 0),(axis_px1, axis_py1), (axis_px1, -axis_py1), 1)
    
    pygame.display.flip()


box_x, box_y = 0, 0
length = 0
end_box_x, end_box_y = 0, 0

def draw_box(start_pos):
    global box_x
    global box_y
    global held
    global length

    start_x, start_y = start_pos
    curr_x, curr_y = pygame.mouse.get_pos()

    width = curr_x - start_x
    height = curr_y - start_y

    length = max(abs(width), abs(height))

    if width < 0: box_x = start_x - length
    else: box_x = start_x

    if height < 0: box_y = start_y - length
    else: box_y = start_y

    pygame.draw.rect(window, (250, 0, 250), (box_x, box_y, length, length), width=2)
    pygame.display.flip()

    
    
def trajectory(pos):
    x = pos[0]
    y = pos[1]

    if size==4: #first load
        a = ((x - WIDTH/2) * 4 / WIDTH)
        b = ((y- WIDTH/2) * 4 / WIDTH)
    else:
        a = ((x) * size / WIDTH) + cord_x
        b = ((y) * size / WIDTH) + cord_y
    
    c = complex(a, b)
    z = 0

    for i in range(max_iter):
        if abs(z) > 4:
            break

        z = z*z + c

        #turn cordinate to pixel
        if size==4:
            x_z = (z.real)*WIDTH/size + WIDTH/2
            y_z = (z.imag)*WIDTH/size + WIDTH/2
        else:
            x_z = (z.real - cord_x)*WIDTH/size 
            y_z = (z.imag - cord_y)*WIDTH/size

        pygame.draw.line(window, (250, 0, 250), (x, y), (x_z, y_z), width=1)
        pygame.display.flip()
        x = x_z
        y = y_z

        


    



drag_begin = -100
drag_delay = 100
start_pos = 0
held = False

render()
prev_size = 4
prev_cord_x, prev_cord_y = 0, 0

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        
        if event.type == pygame.MOUSEBUTTONUP and event.button == 3:
            held = False

    
            if length < 5: #box too small
                continue
            
            size = abs((length) * prev_size / WIDTH)
            if prev_size==4:
                cord_x = ((box_x - WIDTH/2) * prev_size / WIDTH)
                cord_y = ((box_y - WIDTH/2) * prev_size / WIDTH)
            else:
                cord_x = ((box_x) * prev_size / WIDTH) + prev_cord_x
                cord_y = ((box_y) * prev_size / WIDTH) + prev_cord_y
                
            
            render(cord_x, cord_y, size)
            

    
    button = pygame.mouse.get_pressed()
    if button[2]: #right click
        if held==False:
            start_pos = pygame.mouse.get_pos()
            held = True
        draw_box(start_pos)
    elif button[0]: #left click
        trajectory(pygame.mouse.get_pos())
        
        
    pygame.surfarray.blit_array(window, pixels)
    draw_axis()
