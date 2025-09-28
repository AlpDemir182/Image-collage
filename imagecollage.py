import cv2
import os
from PIL import Image
# import python image library

imagefolder = r"/Users/alpdemir/Documents/opencv/imagecollage/images"
# this is the current path of the images

# print(os.getcwd())

os.chdir(imagefolder)
# change the current directory to the working directory

averageheight = 0
averagewidth = 0

numberofimages = len([file for file in os.listdir(imagefolder) if file.endswith(('.jpg', '.jpeg', '.png'))])
# Giving the number of items stored in the folder, but only if it is in the jpg, jpeg, or png format.

for i in os.listdir(imagefolder):
    im = Image.open(os.path.join(imagefolder, i))
    # we are joining the path of every image that is stored in the folder.
    # we are using the for loop because we need to go through every image in the folder.

    width, height = im.size
    # size returns 2 values, one for width  and one for height

    averageheight += height
    averagewidth += width
    # the average width is equal to the average width plus the width, and the same thing goes for the height.

averagewidth = int(averagewidth/numberofimages)
averageheight = int(averageheight/numberofimages)
# we are making the images ready to be used in a video

for i in os.listdir(imagefolder):
    im = Image.open(os.path.join(imagefolder, i))
    imageresize = im.resize((averagewidth,averageheight),Image.LANCZOS )
    # we are resizing the images, and we are also taking care of the image format, and making them the same.

    imageresize.save(os.path.join(imagefolder, i), "JPEG", quality = 95)

def videogenerator():
    videoname = "My First Video"
    os.chdir(r"/Users/alpdemir/Documents/opencv/imagecollage/images")
    images = []

    for i in os.listdir("."):
        if i.endswith(".png"):
            images.append(i)
    # reading every file one-byone, and if the ending is ".png", it will be added to the list

    print(images)

    frame = cv2.imread(os.path.join(".", images[0]))
    # reads the file using "os.path", and joins the path of the file name

    height,width,layers = frame.shape
    # returns the height, width, and layers of the image

    video_format = cv2.Videowriter_fourcc(*'MJPG')
    finalvideo = cv2.VideoWriter(videoname, video_format, 1, (width,height))
    # converting the images into moving pictures (mjpg = moving jpeg)

    for i in images:
        finalvideo.write(cv2.imread(os.path.join(".", i)))
        # each of the images will be added into the final video

    cv2.destroyAllWindows()
    finalvideo.release()

videogenerator()



