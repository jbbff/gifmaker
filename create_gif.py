import imageio.v3 as iio

filenames = ['001.png','004.png','007.png','025.png']
images = []

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('starters.gif', images, duration = 225, loop = 0)