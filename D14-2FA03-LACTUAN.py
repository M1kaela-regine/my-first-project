def cube_volume(side):
    return side ** 3

def display_volume(volume):
    print( "The volume of the cube is: ", volume )

side = float(input("Enter the side's length of the cube: "))

volume = cube_volume(side)
display_volume(volume)


          
