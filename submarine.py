import os
import tkinter
from PIL import ImageTk, Image
from PIL.Image import Transpose

class Submarine:
   
    __image_path: str = os.path.join(os.getcwd(), 'kor.png')

    def __init__(self, canvas):
        self.canvas = canvas
        
       
        image_file = Image.open(self.__image_path)
        image_file = image_file.resize((150, 150), resample=Image.Resampling.LANCZOS)

        self._image_right = ImageTk.PhotoImage(image_file)  
             
        
        # 2. Создаем зеркальную картинку
        self._image_left = ImageTk.PhotoImage(image_file.transpose(Image.FLIP_LEFT_RIGHT))
        
        # 3. Создаем объект на холсте и сохраняем ID в self.image
        self.image = self.canvas.create_image(200, 200, image=self._image_right)

    def __del__(self):
        # Проверка на случай, если объект не успел создаться
        if hasattr(self, 'image'):
            self.canvas.delete(self.image)

    def move(self, event):
        if event.keysym == "Up":
            self.canvas.move(self.image, 0, -5)
        elif event.keysym == "Down":
            self.canvas.move(self.image, 0, 5)
        elif event.keysym == "Left":
            self.canvas.move(self.image, -5, 0)
            # Меняем на левую картинку
            self.canvas.itemconfig(self.image, image=self._image_left)
        elif event.keysym == "Right":
            self.canvas.move(self.image, 5, 0)
            # Меняем на правую картинку
            self.canvas.itemconfig(self.image, image=self._image_right)
