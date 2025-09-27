"""
DSC 20 Project
Name(s): Jasdeep Sandhu
PID(s):  A16840028
Sources: None
"""

import numpy as np
import os
from PIL import Image
from pydub import AudioSegment

NUM_CHANNELS = 3


# --------------------------------------------------------------------------- #

def img_read_helper(path):
    """
    Creates an RGBImage object from the given image file
    """
    # Open the image in RGB
    img = Image.open(path).convert("RGB")
    # Convert to numpy array and then to a list
    matrix = np.array(img).tolist()
    # Use student's code to create an RGBImage object
    return RGBImage(matrix)


def img_save_helper(path, image):
    """
    Saves the given RGBImage instance to the given path
    """
    # Convert list to numpy array
    img_array = np.array(image.get_pixels())
    # Convert numpy array to PIL Image object
    img = Image.fromarray(img_array.astype(np.uint8))
    # Save the image object to path
    img.save(path)


# --------------------------------------------------------------------------- #

# Part 1: RGB Image #
class RGBImage:
    """
    Represents an image in RGB format
    """

    def __init__(self, pixels):
        """
        Initializes a new RGBImage object

        # Test with non-rectangular list
        >>> pixels = [
        ...              [[255, 255, 255], [255, 255, 255]],
        ...              [[255, 255, 255]]
        ...          ]
        >>> RGBImage(pixels)
        Traceback (most recent call last):
        ...
        TypeError

        # Test instance variables
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img.pixels
        [[[255, 255, 255], [0, 0, 0]]]
        >>> img.num_rows
        1
        >>> img.num_cols
        2
        """
        # YOUR CODE GOES HERE #
        # Raise exceptions here
        if not isinstance(pixels, list):
            raise TypeError()
        row_length = len(pixels[0])
        for row in pixels:
            if not isinstance(row, list) and len(row) < 1:
                raise TypeError()
            if len(row) != row_length:
                raise TypeError()
            for pixel in row:
                if not isinstance(pixel, list) or len(pixel) != 3:
                    raise TypeError()
                for rgb in pixel:
                    if rgb > 255 or rgb < 0:
                        raise ValueError()
            
        self.pixels = pixels
        self.num_rows = len(pixels)
        self.num_cols = len(pixels[0])

    def size(self):
        """
        Returns the size of the image in (rows, cols) format

        # Make sure to complete __init__ first
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img.size()
        (1, 2)
        """
        # YOUR CODE GOES HERE #
        return (self.num_rows, self.num_cols)

    def get_pixels(self):
        """
        Returns a copy of the image pixel array

        # Make sure to complete __init__ first
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img_pixels = img.get_pixels()

        # Check if this is a deep copy
        >>> img_pixels                               # Check the values
        [[[255, 255, 255], [0, 0, 0]]]
        >>> id(pixels) != id(img_pixels)             # Check outer list
        True
        >>> id(pixels[0]) != id(img_pixels[0])       # Check row
        True
        >>> id(pixels[0][0]) != id(img_pixels[0][0]) # Check pixel
        True
        """
        # YOUR CODE GOES HERE #
        return [[[rgb for rgb in pixel] for pixel in row] for row in self.pixels]

    def copy(self):
        """
        Returns a copy of this RGBImage object

        # Make sure to complete __init__ first
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img_copy = img.copy()

        # Check that this is a new instance
        >>> id(img_copy) != id(img)
        True
        """
        # YOUR CODE GOES HERE #
        return RGBImage(self.get_pixels())

    def get_pixel(self, row, col):
        """
        Returns the (R, G, B) value at the given position

        # Make sure to complete __init__ first
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)

        # Test with an invalid index
        >>> img.get_pixel(1, 0)
        Traceback (most recent call last):
        ...
        ValueError

        # Run and check the returned value
        >>> img.get_pixel(0, 0)
        (255, 255, 255)
        """
        # YOUR CODE GOES HERE #
        if not isinstance(row, int) or not isinstance(col, int):
            raise TypeError()
        if row > self.num_rows - 1 or row < 0:
            raise ValueError()
        if col > self.num_cols - 1 or col < 0:
            raise ValueError()
        
        return tuple(self.pixels[row][col])

    def set_pixel(self, row, col, new_color):
        """
        Sets the (R, G, B) value at the given position

        # Make sure to complete __init__ first
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)

        # Test with an invalid new_color tuple
        >>> img.set_pixel(0, 0, (256, 0, 0))
        Traceback (most recent call last):
        ...
        ValueError

        # Check that the R/G/B value with negative is unchanged
        >>> img.set_pixel(0, 0, (-1, 0, 0))
        >>> img.pixels
        [[[255, 0, 0], [0, 0, 0]]]
        """
        # YOUR CODE GOES HERE #
        if not isinstance(row, int) or not isinstance(col, int):
            raise TypeError()
        if row > self.num_rows - 1 or row < 0:
            raise ValueError()
        if col > self.num_cols - 1 or col < 0:
            raise ValueError()
        
        if not isinstance(new_color, tuple) or len(new_color) != 3:
            raise TypeError()
        
        for i in new_color:
            if not isinstance(i, int):
                raise TypeError()
            if i > 255:
                raise ValueError()
            
        for i in range(3):
            if new_color[i] >= 0:
                self.pixels[row][col][i] = new_color[i]



# Part 2: Image Processing Template Methods #
class ImageProcessingTemplate:
    """
    Contains assorted image processing methods
    Intended to be used as a parent class
    """

    def __init__(self):
        """
        Creates a new ImageProcessingTemplate object

        # Check that the cost was assigned
        >>> img_proc = ImageProcessingTemplate()
        >>> img_proc.cost
        0
        """
        # YOUR CODE GOES HERE #
        self.cost = 0

    def get_cost(self):
        """
        Returns the current total incurred cost

        # Check that the cost value is returned
        >>> img_proc = ImageProcessingTemplate()
        >>> img_proc.cost = 50 # Manually modify cost
        >>> img_proc.get_cost()
        50
        """
        # YOUR CODE GOES HERE #
        return self.cost

    def negate(self, image):
        """
        Returns a negated copy of the given image

        # Check if this is returning a new RGBImage instance
        >>> img_proc = ImageProcessingTemplate()
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img_negate = img_proc.negate(img)
        >>> id(img) != id(img_negate) # Check for new RGBImage instance
        True

        # The following is a description of how this test works
        # 1 Create a processor
        # 2/3 Read in the input and expected output
        # 4 Modify the input
        # 5 Compare the modified and expected
        # 6 Write the output to file
        # You can view the output in the img/out/ directory
        >>> img_proc = ImageProcessingTemplate()                              # 1
        >>> img = img_read_helper('img/test_image_32x32.png')                 # 2
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_negate.png')  # 3
        >>> img_negate = img_proc.negate(img)                                 # 4
        >>> img_negate.pixels == img_exp.pixels # Check negate output         # 5
        True
        >>> img_save_helper('img/out/test_image_32x32_negate.png', img_negate)# 6
        """
        # YOUR CODE GOES HERE #
        negated = [[[255 - rgb for rgb in pixel] for pixel in row] for row in image.pixels]
        return RGBImage(negated)


    def grayscale(self, image):
        """
        Returns a grayscale copy of the given image

        # See negate for info on this test
        # You can view the output in the img/out/ directory
        >>> img_proc = ImageProcessingTemplate()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_gray.png')
        >>> img_gray = img_proc.grayscale(img)
        >>> img_gray.pixels == img_exp.pixels # Check grayscale output
        True
        >>> img_save_helper('img/out/test_image_32x32_gray.png', img_gray)
        """
        # YOUR CODE GOES HERE #
        gray = [[[sum(pixel) // 3 for rgb in pixel] for pixel in row] for row in image.pixels]
        return RGBImage(gray)

    def rotate_180(self, image):
        """
        Returns a rotated version of the given image

        # See negate for info on this test
        # You can view the output in the img/out/ directory
        >>> img_proc = ImageProcessingTemplate()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_rotate.png')
        >>> img_rotate = img_proc.rotate_180(img)
        >>> img_rotate.pixels == img_exp.pixels # Check rotate_180 output
        True
        >>> img_save_helper('img/out/test_image_32x32_rotate.png', img_rotate)
        """
        # YOUR CODE GOES HERE #
        rotated = [row[::-1] for row in image.pixels[::-1]]
        return RGBImage(rotated)


    def get_average_brightness(self, image):
        """
        Returns the average brightness for the given image

        >>> img_proc = ImageProcessingTemplate()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_proc.get_average_brightness(img)
        86
        """
        # YOUR CODE GOES HERE #
        img_size = image.num_rows * image.num_cols
        total_brightness = sum(sum(sum(pixel) // 3 for pixel in row) for row in image.pixels)
        return total_brightness // img_size


    def adjust_brightness(self, image, intensity):
        """
        Returns a new image with adjusted brightness level

        >>> img_proc = ImageProcessingTemplate()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_adjusted.png')
        >>> img_adjust = img_proc.adjust_brightness(img, 1.2)
        >>> img_adjust.pixels == img_exp.pixels # Check adjust_brightness
        True
        >>> img_save_helper('img/out/test_image_32x32_adjusted.png', img_adjust)
        """
        # YOUR CODE GOES HERE #
        if not isinstance(intensity, float):
            raise TypeError()
        adjusted = [[[int(rgb * intensity) if ((rgb * intensity >= 0) and (rgb * intensity <= 255)) else 0 if (rgb * intensity < 0) else 255 for rgb in pixel] for pixel in row] for row in image.pixels]
        return RGBImage(adjusted)


# Part 3: Standard Image Processing Methods #
class StandardImageProcessing(ImageProcessingTemplate):
    """
    Represents a standard tier of an image processor
    """

    def __init__(self):
        """
        Creates a new StandardImageProcessing object

        # Check that the cost was assigned
        >>> img_proc = StandardImageProcessing()
        >>> img_proc.cost
        0
        """
        # YOUR CODE GOES HERE #
        super().__init__()
        self.free = 0

    def negate(self, image):
        """
        Returns a negated copy of the given image

        # Check the expected cost
        >>> img_proc = StandardImageProcessing()
        >>> img_in = img_read_helper('img/square_32x32.png')
        >>> negated = img_proc.negate(img_in)
        >>> img_proc.get_cost()
        5

        # Check that negate works the same as in the parent class
        >>> img_proc = StandardImageProcessing()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_negate.png')
        >>> img_negate = img_proc.negate(img)
        >>> img_negate.pixels == img_exp.pixels # Check negate output
        True
        """
        # YOUR CODE GOES HERE #
        if self.free == 0:
            self.cost += 5
        else:
            self.free -= 1
        return super().negate(image)

    def grayscale(self, image):
        """
        Returns a grayscale copy of the given image
        # Check the expected cost
        >>> img_proc = StandardImageProcessing()
        >>> img_in = img_read_helper('img/square_32x32.png')
        >>> grayed = img_proc.grayscale(img_in)
        >>> img_proc.get_cost()
        6

        # Check that negate works the same as in the parent class
        >>> img_proc = StandardImageProcessing()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_gray.png')
        >>> img_gray = img_proc.grayscale(img)
        >>> img_gray.pixels == img_exp.pixels # Check negate output
        True
        """
        # YOUR CODE GOES HERE #
        if self.free == 0:
            self.cost += 6
        else:
            self.free -= 1
        return super().grayscale(image)

    def rotate_180(self, image):
        """
        Returns a rotated version of the given image
        # Check the expected cost
        >>> img_proc = StandardImageProcessing()
        >>> img_in = img_read_helper('img/square_32x32.png')
        >>> rotate = img_proc.rotate_180(img_in)
        >>> img_proc.get_cost()
        10

        # Check that negate works the same as in the parent class
        >>> img_proc = StandardImageProcessing()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_rotate.png')
        >>> img_rotate = img_proc.rotate_180(img)
        >>> img_rotate.pixels == img_exp.pixels # Check negate output
        True
        """
        # YOUR CODE GOES HERE #
        if self.free == 0:
            self.cost += 10
        else: 
            self.free -= 1
        return super().rotate_180(image)

    def adjust_brightness(self, image, intensity):
        """
        Returns a new image with adjusted brightness level
        # Check the expected cost
        >>> img_proc = StandardImageProcessing()
        >>> img_in = img_read_helper('img/square_32x32.png')
        >>> adjusted = img_proc.adjust_brightness(img_in, 1.2)
        >>> img_proc.get_cost()
        1

        # Check that negate works the same as in the parent class
        >>> img_proc = StandardImageProcessing()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_adjusted.png')
        >>> img_adjusted = img_proc.adjust_brightness(img, 1.2)
        >>> img_adjusted.pixels == img_exp.pixels # Check negate output
        True
        """
        # YOUR CODE GOES HERE #
        if self.free == 0:
            self.cost += 1
        else:
            self.free -= 1
        return super().adjust_brightness(image, intensity)

    def redeem_coupon(self, amount):
        """
        Makes the given number of methods calls free

        # Check that the cost does not change for a call to negate
        # when a coupon is redeemed
        >>> img_proc = StandardImageProcessing()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_proc.redeem_coupon(1)
        >>> img = img_proc.rotate_180(img)
        >>> img_proc.get_cost()
        0
        """
        # YOUR CODE GOES HERE #
        if not isinstance(amount, int):
            raise TypeError('Amount must be an int')
        if amount <= 0:
            raise ValueError('Amount must be positive')
        
        self.free = amount


# Part 4: Premium Image Processing Methods #
class PremiumImageProcessing(ImageProcessingTemplate):
    """
    Represents a paid tier of an image processor
    """

    def __init__(self):
        """
        Creates a new PremiumImageProcessing object

        # Check the expected cost
        >>> img_proc = PremiumImageProcessing()
        >>> img_proc.get_cost()
        50
        """
        # YOUR CODE GOES HERE #
        super().__init__
        self.cost = 50

    def pixelate(self, image, block_dim):
        """
        Returns a pixelated version of the image, where block_dim is the size of 
        the square blocks.

        # Check output
        >>> img_proc = PremiumImageProcessing()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_pixelate = img_proc.pixelate(img, 4)
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_pixelate.png')
        >>> img_exp.pixels == img_pixelate.pixels # Check pixelate output
        True
        >>> img_save_helper('img/out/test_image_32x32_pixelate.png', img_pixelate)
        """
        # YOUR CODE GOES HERE #
        pixels = image.pixels
        blurred_pixels = image.pixels
        for i in range(0, image.num_rows, block_dim):
            for j in range(0, image.num_cols, block_dim):
                r_sum = 0
                g_sum = 0
                b_sum = 0
                count = 0
                for block_i in range(i, min(i + block_dim, image.num_rows)):
                    for block_j in range(j, min(j + block_dim, image.num_cols)):
                        r, g, b = pixels[block_i][block_j]
                        r_sum += r
                        g_sum += g
                        b_sum += b
                        count += 1

                r_avg = r_sum // count
                g_avg = g_sum // count
                b_avg = b_sum // count

                for block_i in range(i, min(i + block_dim, image.num_rows)):
                    for block_j in range(j, min(j + block_dim, image.num_cols)):
                        blurred_pixels[block_i][block_j] = [r_avg, g_avg, b_avg]
        return RGBImage(blurred_pixels)
                

    def edge_highlight(self, image):
        """
        Returns a new image with the edges highlighted

        # Check output
        >>> img_proc = PremiumImageProcessing()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_edge = img_proc.edge_highlight(img)
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_edge.png')
        >>> img_exp.pixels == img_edge.pixels # Check edge_highlight output
        True
        >>> img_save_helper('img/out/test_image_32x32_edge.png', img_edge)
        """
        # YOUR CODE GOES HERE #
        single_vals = [[sum(pixel) // 3 for pixel in row] for row in image.pixels]

        kernel = [
            [-1, -1, -1],
            [-1, 8, -1],
            [-1, -1, -1]
        ]

        def apply_kernel(i, j):
            value = 0
            for kernel_i in range(-1, 2):
                for kernel_j in range(-1, 2):
                    ni = i + kernel_i
                    nj = j + kernel_j
                    if 0 <= ni < image.num_rows and 0 <= nj < image.num_cols:
                        value += kernel[kernel_i + 1][kernel_j + 1] * single_vals[ni][nj]
            return max(0, min(255, value))
        
        new_pixels = [[[apply_kernel(i, j)] * 3 for j in range(image.num_cols)] for i in range(image.num_rows)]
        return RGBImage(new_pixels)



# --------------------------------------------------------------------------- #

def audio_read_helper(path):
    """
    Creates an AudioWave object from the given audio file
    """
    # Load the audio file
    audio = AudioSegment.from_file(file = path,  
                                  format = path.split('.')[-1])    
    # Convert to mono if it's stereo
    audio = audio.set_channels(1)
    # Get the raw audio data
    raw_data = np.array(audio.get_array_of_samples()).tolist()
    return AudioWave(raw_data)


def audio_save_helper(path, audio, sample_rate = 44100):
    """
    Saves the given AudioWave instance to the given path
    """
    # Convert list to numpy array
    audio_array = np.array(audio.wave).astype(np.int16)
    # Convert the NumPy array back to an AudioSegment
    audio_segment = AudioSegment(
        audio_array.tobytes(), 
        frame_rate=sample_rate,
        sample_width=audio_array.dtype.itemsize,
        channels=1
    )
    
    # Export the audio segment to a wav file
    audio_segment.export(path, format="wav")


# --------------------------------------------------------------------------- #
# Part 5: Multimedia Processing
class AudioWave():
    """
        Represents audio through a 1-dimensional array of amplitudes
    """
    def __init__(self, amplitudes):
        self.wave = amplitudes

## TODO: PremiumPlusMultimediaProcessing Class Implementation
class PremiumPlusMultimediaProcessing(PremiumImageProcessing):
    def __init__(self):
        super().__init__()
        self.cost = 75

    def reverse_song(self, audio):
        if not isinstance(audio, AudioWave):
            raise TypeError('audio must be an AudioWave object')
        return AudioWave(audio.wave[::-1])
    
    def slow_down(self, audio, factor):
        if not isinstance(audio, AudioWave):
            raise TypeError('audio must be an AudioWave object')
        if not isinstance(factor, int):
            raise TypeError('factor must be an int')
        if factor <= 0:
            raise ValueError('factor must be positive')
        
        return AudioWave([j for sub in [[i] * factor for i in audio.wave] for j in sub]) #help from StackOverflow https://stackoverflow.com/questions/29244286/how-to-flatten-a-2d-list-to-1d-without-using-numpy

    def speed_up(self, audio, factor):
        if not isinstance(audio, AudioWave):
            raise TypeError('audio must be an AudioWave object')
        if not isinstance(factor, int):
            raise TypeError('factor must be an int')
        if factor <= 0:
            raise ValueError('factor must be positive')
        
        return AudioWave([audio.wave[i] for i in range(0, len(audio.wave), factor)])
    
    def reverb(self, audio):
        if not isinstance(audio, AudioWave):
            raise TypeError('audio must be an AudioWave object')
        
        return AudioWave(audio.wave[:4] + [round(audio.wave[i] * 1.0 + audio.wave[i-1] * 0.8 + audio.wave[i-2] * 0.6 + audio.wave[i-3] * 0.4 + audio.wave[i-4] * 0.2) for i in range(4, len(audio.wave))])
    
    def clip_song(self, audio, start, end):
        if not isinstance(audio, AudioWave):
            raise TypeError('audio must be an AudioWave object')
        if not isinstance(start, int) or not isinstance(end, int):
            raise TypeError('start and end must be ints')
        if start < 0 or start > 100:
            raise ValueError('start must be between 0 to 100')
        if end < 0 or end > 100:
            raise ValueError('end must be between 0 to 100')
        
        start_index = (len(audio.wave) * start) // 100
        end_index = (len(audio.wave) * end) // 100
        return AudioWave(audio.wave[start_index:end_index+1])
        

# Part 6: Image KNN Classifier #
class ImageKNNClassifier:
    """
    Represents a simple KNNClassifier
    """

    def __init__(self, k_neighbors):
        """
        Creates a new KNN classifier object
        """
        # YOUR CODE GOES HERE #
        self.k_neighbors = k_neighbors
        self.data = None

    def fit(self, data):
        """
        Stores the given set of data and labels for later
        """
        # YOUR CODE GOES HERE #
        if len(data) < self.k_neighbors:
            raise ValueError(f"Data needs at least {self.k_neighbors} elements")
        self.data = data

    def distance(self, image1, image2):
        """
        Returns the distance between the given images

        >>> img1 = img_read_helper('img/steve.png')
        >>> img2 = img_read_helper('img/knn_test_img.png')
        >>> knn = ImageKNNClassifier(3)
        >>> knn.distance(img1, img2)
        15946.312896716909
        """
        # YOUR CODE GOES HERE #
        if not isinstance(image1, RGBImage) or not isinstance(image2, RGBImage):
            raise TypeError('images must be a RGBImage object')
        if image1.size() != image2.size():
            raise ValueError('images must be of the same size')
        img1_rgb = [rgb for pixel in image1.pixels for row in pixel for rgb in row]
        img2_rgb = [rgb for pixel in image2.pixels for row in pixel for rgb in row]
        return sum([(img1_rgb[i] - img2_rgb[i])**2 for i in range(len(img1_rgb))]) ** (1/2)

    def vote(self, candidates):
        """
        Returns the most frequent label in the given list

        >>> knn = ImageKNNClassifier(3)
        >>> knn.vote(['label1', 'label2', 'label2', 'label2', 'label1'])
        'label2'
        """
        # YOUR CODE GOES HERE #
        label_count = {}
        for label in candidates:
            if label in label_count:
                label_count[label] = label_count[label] + 1
            else:
                label_count[label] = 1
        return max(label_count, key=label_count.get) #help from https://stackoverflow.com/questions/268272/getting-key-with-maximum-value-in-dictionary

    def predict(self, image):
        """
        Predicts the label of the given image using the labels of
        the K closest neighbors to this image

        The test for this method is located in the knn_tests method below
        """
        # YOUR CODE GOES HERE #
        if self.data is None:
            raise ValueError('fit() must be run before predict')
        distances = [(self.distance(image, train_image), label) for train_image, label in self.data]
        distances.sort(key = lambda x: x[0])
        nearest_k = distances[:self.k_neighbors]
        return self.vote(nearest_k)[1]


def knn_tests(test_img_path):
    """
    Function to run knn tests

    >>> knn_tests('img/knn_test_img.png')
    'nighttime'
    """
    # Read all of the sub-folder names in the knn_data folder
    # These will be treated as labels
    path = 'knn_data'
    data = []
    for label in os.listdir(path):
        label_path = os.path.join(path, label)
        # Ignore non-folder items
        if not os.path.isdir(label_path):
            continue
        # Read in each image in the sub-folder
        for img_file in os.listdir(label_path):
            train_img_path = os.path.join(label_path, img_file)
            img = img_read_helper(train_img_path)
            # Add the image object and the label to the dataset
            data.append((img, label))

    # Create a KNN-classifier using the dataset
    knn = ImageKNNClassifier(5)

    # Train the classifier by providing the dataset
    knn.fit(data)

    # Create an RGBImage object of the tested image
    test_img = img_read_helper(test_img_path)

    # Return the KNN's prediction
    predicted_label = knn.predict(test_img)
    return predicted_label
